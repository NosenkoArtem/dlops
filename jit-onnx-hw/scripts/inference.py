import json
import os
import time
from pathlib import Path

import numpy as np
import onnxruntime as ort

from src.config import config


class OnnxRuntimeExecutor:
    WARMUP_ITERS = 3
    DEFAULT_BEST_CPU_CONFIG = {
        "profile_name": "run_cpu_intra_8",
        "execution_mode": "sequential",
        "intra_op_num_threads": 8,
        "inter_op_num_threads": 0,
    }

    def __init__(self, config):
        self.model_path = Path(config.output_dir)
        self.profile_path = Path(config.profile_dir)
        self.profile_iters = config.profile_iters
        self.optimized_path = Path(config.optim_dir)
        self.project_path = self.model_path.parent
        self.input_h = config.input_h
        self.input_w = config.input_w
        self.metrics = {}
        self.best_cpu_config = self.DEFAULT_BEST_CPU_CONFIG.copy()

        if not self.model_path.is_file():
            raise FileNotFoundError(
                f"ONNX model not found at {self.model_path}. Run make export2onnx first."
            )
        if self.profile_iters <= 0:
            raise ValueError("profile_iters must be a positive integer")

        self.profile_path.mkdir(parents=True, exist_ok=True)

    @staticmethod
    def _validate_cpu_num(cpu_num):
        if not isinstance(cpu_num, int) or isinstance(cpu_num, bool) or cpu_num <= 0:
            raise ValueError("cpu_num must be a positive integer")

    def _run_profiled(self, profile_name, options, settings, model_path=None):
        selected_model_path = Path(model_path or self.model_path)
        if not selected_model_path.is_file():
            raise FileNotFoundError(f"ONNX model not found at {selected_model_path}")

        timing_session = ort.InferenceSession(
            str(selected_model_path),
            options,
            providers=["CPUExecutionProvider"],
        )
        data = np.ones(
            (1, 3, self.input_h, self.input_w),
            dtype=np.float32,
        )
        input_name = timing_session.get_inputs()[0].name
        output_name = timing_session.get_outputs()[0].name

        for _ in range(self.WARMUP_ITERS):
            timing_session.run([output_name], {input_name: data})

        latencies_ms = []
        for _ in range(self.profile_iters):
            started_at = time.perf_counter()
            result = timing_session.run([output_name], {input_name: data})
            latencies_ms.append((time.perf_counter() - started_at) * 1000)

        options.enable_profiling = True
        options.profile_file_prefix = str(self.profile_path / profile_name)
        profile_session = ort.InferenceSession(
            str(selected_model_path),
            options,
            providers=["CPUExecutionProvider"],
        )
        profile_input_name = profile_session.get_inputs()[0].name
        profile_output_name = profile_session.get_outputs()[0].name
        profile_session.run(
            [profile_output_name],
            {profile_input_name: data},
        )

        generated_profile_path = Path(profile_session.end_profiling())
        del profile_session
        del timing_session
        final_profile_path = self.profile_path / f"{profile_name}.json"
        generated_profile_path.replace(final_profile_path)

        metric = {
            "profile_name": profile_name,
            "model_path": self._path_for_report(selected_model_path),
            "profile_path": self._path_for_report(final_profile_path),
            "input_shape": list(data.shape),
            "output_shape": list(result[0].shape),
            "warmup_iters": self.WARMUP_ITERS,
            "profile_iters": self.profile_iters,
            "profiled_iters": 1,
            "mean_ms": float(np.mean(latencies_ms)),
            "median_ms": float(np.median(latencies_ms)),
            "p95_ms": float(np.percentile(latencies_ms, 95)),
            "settings": settings,
        }
        self.metrics[profile_name] = metric

        print(
            f"{profile_name}: mean={metric['mean_ms']:.3f} ms, "
            f"median={metric['median_ms']:.3f} ms, "
            f"p95={metric['p95_ms']:.3f} ms, "
            f"profile={final_profile_path}"
        )
        return result[0]

    def _path_for_report(self, path):
        resolved_path = Path(path).resolve()
        try:
            return str(resolved_path.relative_to(self.project_path.resolve()))
        except ValueError:
            return str(resolved_path)

    def run_cpu(self):
        ## Шаг 1.0 Реализуем базовый инференс на CPU с профилированием
        options = ort.SessionOptions()
        settings = {
            "execution_mode": "default_sequential",
            "intra_op_num_threads": 0,
            "inter_op_num_threads": 0,
            "graph_optimization_level": "default_enable_all",
        }
        return self._run_profiled("run_cpu", options, settings)

    def run_cpu_intra_threads(self, cpu_num):
        ## Шаг 1.1 Рeализовать инференс с поддержкой различного количества intra_op_num_threads
        self._validate_cpu_num(cpu_num)
        options = ort.SessionOptions()
        options.execution_mode = ort.ExecutionMode.ORT_SEQUENTIAL
        options.intra_op_num_threads = cpu_num
        settings = {
            "execution_mode": "sequential",
            "intra_op_num_threads": cpu_num,
            "inter_op_num_threads": 0,
            "graph_optimization_level": "default_enable_all",
        }
        return self._run_profiled(
            f"run_cpu_intra_{cpu_num}",
            options,
            settings,
        )

    def run_cpu_inter_threads(self, cpu_num):
        ## Шаг 1.2 Реализовать инференс с параллельным исполнением графа
        self._validate_cpu_num(cpu_num)
        options = ort.SessionOptions()
        options.execution_mode = ort.ExecutionMode.ORT_PARALLEL
        options.intra_op_num_threads = 1
        options.inter_op_num_threads = cpu_num
        settings = {
            "execution_mode": "parallel",
            "intra_op_num_threads": 1,
            "inter_op_num_threads": cpu_num,
            "graph_optimization_level": "default_enable_all",
        }
        return self._run_profiled(
            f"run_cpu_inter_{cpu_num}",
            options,
            settings,
        )

    def run_cpu_fast(self):
        # Шаг 1.3: лучшие CPU-настройки и максимальная оптимизация графа.
        options = ort.SessionOptions()
        self._apply_best_cpu_config(options)
        options.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_ALL
        options.optimized_model_filepath = str(self.optimized_path)

        settings = {
            "selected_from_profile": self.best_cpu_config["profile_name"],
            "execution_mode": self.best_cpu_config["execution_mode"],
            "intra_op_num_threads": self.best_cpu_config[
                "intra_op_num_threads"
            ],
            "inter_op_num_threads": self.best_cpu_config[
                "inter_op_num_threads"
            ],
            "graph_optimization_level": "enable_all",
            "optimized_model_filepath": self._path_for_report(
                self.optimized_path
            ),
        }
        return self._run_profiled("run_cpu_fast", options, settings)

    def run_cpu_optimal(self):
        # Шаг 1.4: инференс уже оптимизированной модели.
        if not self.optimized_path.is_file():
            raise FileNotFoundError(
                f"Optimized ONNX model not found at {self.optimized_path}. "
                "Run run_cpu_fast first."
            )

        options = ort.SessionOptions()
        self._apply_best_cpu_config(options)
        options.graph_optimization_level = ort.GraphOptimizationLevel.ORT_DISABLE_ALL

        settings = {
            "selected_from_profile": self.best_cpu_config["profile_name"],
            "execution_mode": self.best_cpu_config["execution_mode"],
            "intra_op_num_threads": self.best_cpu_config[
                "intra_op_num_threads"
            ],
            "inter_op_num_threads": self.best_cpu_config[
                "inter_op_num_threads"
            ],
            "graph_optimization_level": "disable_all_preoptimized_model",
        }
        return self._run_profiled(
            "run_cpu_optimal",
            options,
            settings,
            model_path=self.optimized_path,
        )

    def select_best_cpu_config(self):
        candidate_metrics = {
            name: metric
            for name, metric in self.metrics.items()
            if name.startswith("run_cpu_intra_")
            or name.startswith("run_cpu_inter_")
        }
        if not candidate_metrics:
            raise RuntimeError("Run CPU benchmarks before selecting the best configuration")

        best_metric = min(
            candidate_metrics.values(),
            key=lambda metric: metric["mean_ms"],
        )
        best_settings = best_metric["settings"]
        self.best_cpu_config = {
            "profile_name": best_metric["profile_name"],
            "execution_mode": best_settings["execution_mode"],
            "intra_op_num_threads": best_settings["intra_op_num_threads"],
            "inter_op_num_threads": best_settings["inter_op_num_threads"],
        }
        print(
            "Selected best CPU configuration: "
            f"{self.best_cpu_config['profile_name']} "
            f"({best_metric['mean_ms']:.3f} ms mean)"
        )
        return self.best_cpu_config.copy()

    def _apply_best_cpu_config(self, options):
        if self.best_cpu_config["execution_mode"] == "parallel":
            options.execution_mode = ort.ExecutionMode.ORT_PARALLEL
        else:
            options.execution_mode = ort.ExecutionMode.ORT_SEQUENTIAL

        options.intra_op_num_threads = self.best_cpu_config[
            "intra_op_num_threads"
        ]
        options.inter_op_num_threads = self.best_cpu_config[
            "inter_op_num_threads"
        ]

    def save_benchmark_summary(self):
        summary_path = self.profile_path / "benchmark_summary.json"
        summary = {
            "logical_cpu_count": os.cpu_count(),
            "best_cpu_config": self.best_cpu_config,
            "results": list(self.metrics.values()),
        }
        with open(summary_path, "w", encoding="utf-8") as summary_file:
            json.dump(summary, summary_file, ensure_ascii=False, indent=2)
        print(f"Benchmark summary: {summary_path}")
        return summary_path

    def print_benchmark_summary(self):
        print("\nCPU benchmark summary:")
        for metric in self.metrics.values():
            print(
                f"- {metric['profile_name']}: "
                f"mean={metric['mean_ms']:.3f} ms, "
                f"median={metric['median_ms']:.3f} ms, "
                f"p95={metric['p95_ms']:.3f} ms"
            )

    def run_gpu_iobinding(self):
        # TODO Шаг 2.1. Реализовать GPU инференс с iobinding + профилирование
        raise NotImplementedError

    def run_gpu_with_cuda_graph(self):
        # TODO Шаг 2.2. Реализовать GPU инференс с опцией "enable_cuda_graph" + профилирование
        raise NotImplementedError

    # !!!!
    # Задания с GPU не обязательные. Если у вас под рукой есть GPU и есть силы и желание продолжать:)
    # Для них необходимо поставить библиотеку onnxruntime-gpu==1.18.1
    # !!!!

    def run_gpu(self):
        ## Шаг 2.0 Реализуем базовый инференс на CPU с профилированием
        options = ort.SessionOptions()
        options.enable_profiling = True

        providers = ['GPUExecutionProvider']
        session = ort.InferenceSession(self.model_path, options, providers=providers)

        data = np.ones([1, 3, 512, 512]).astype(np.float32)

        input_name = session.get_inputs()[0].name
        output_name = session.get_outputs()[0].name
        for iter in range(self.profile_iters):  # Делаем инференс N раз для корректных статистик
            result = session.run([output_name], {input_name: data})
        session.end_profiling(f"{self.profile_path}/onnxruntime_gpu.json")
        return result[0]

    def run_gpu_with_max_workspace(self):
        # TODO Шаг 2.3. Подобрать оптимальное значение "cudnn_conv_use_max_workspace"
        raise NotImplementedError

    def run_gpu_fast(self):
        # TODO Шаг 2.4 На базе анализа профайлинга реализовать с опциями, максимально ускоряющими инференс (относительно run_gpu)
        # TODO Добавить максимальный уровень применяемых оптимизаций
        # TODO Добавить сохранение модели с помощью options.optimized_model_filepath
        raise NotImplementedError

    def run_gpu_optimal(self):
        # TODO Шаг 2.5 Реализовать запуск с сохраненной моделью из шага 2.4
        raise NotImplementedError


if __name__ == "__main__":
    inference_engine = OnnxRuntimeExecutor(config)

    outputs = {"run_cpu": inference_engine.run_cpu()}
    for cpu_num in [1, 4, 8, 16]:
        outputs[f"run_cpu_intra_{cpu_num}"] = (
            inference_engine.run_cpu_intra_threads(cpu_num)
        )
    for cpu_num in [1, 4, 8, 16]:
        outputs[f"run_cpu_inter_{cpu_num}"] = (
            inference_engine.run_cpu_inter_threads(cpu_num)
        )

    inference_engine.select_best_cpu_config()
    outputs["run_cpu_fast"] = inference_engine.run_cpu_fast()
    outputs["run_cpu_optimal"] = inference_engine.run_cpu_optimal()

    baseline_output = outputs["run_cpu"]
    for method_name, output in outputs.items():
        if not np.allclose(baseline_output, output, rtol=1e-4, atol=1e-4):
            raise RuntimeError(f"Output mismatch for {method_name}")

    inference_engine.print_benchmark_summary()
    inference_engine.save_benchmark_summary()
