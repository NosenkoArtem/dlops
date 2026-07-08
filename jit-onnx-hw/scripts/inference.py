import numpy as np
import onnxruntime as ort

from src.config import config


class OnnxRuntimeExecutor():
    def __init__(self, config):
        self.model_path = config.output_dir
        self.profile_path = config.profile_dir
        self.profile_iters = config.profile_iters
        self.optimized_path = config.optim_dir

    def run_cpu(self):
        ## Шаг 1.0 Реализуем базовый инференс на CPU с профилированием
        options = ort.SessionOptions()
        options.enable_profiling = True

        providers = ['CPUExecutionProvider']
        session = ort.InferenceSession(self.model_path, options, providers=providers)

        data = np.ones([1, 3, 512, 512]).astype(np.float32)

        input_name = session.get_inputs()[0].name
        output_name = session.get_outputs()[0].name

        for iter in range(self.profile_iters):  # Делаем инференс N раз для корректных статистик
            result = session.run([output_name], {input_name: data})
        session.end_profiling(f'{self.profile_path}/onnxruntime_cpu.json')
        return result[0]

    def run_cpu_intra_threads(self, cpu_num):
        ## Шаг 1.1 Рeализовать инференс с поддержкой различного количества intra_op_num_threads
        ## TODO Провести профилирование 3-4 вариантов количества ядер, выбрать оптимальное значение
        raise NotImplementedError

    def run_cpu_inter_threads(self, cpu_num):
        ## Шаг 1.2 Реализовать инференс с параллельным исполнением графа
        ## TODO Провести профилирование 3-4 вариантов количества ядер, выбрать оптимальное значение
        raise NotImplementedError

    def run_cpu_fast(self):
        # TODO Шаг 1.3 На базе анализа профайлинга реализовать с опциями максимально ускоряющими инференс (относительно run_cpu)
        # TODO Добавить максимальный уровень применяемых оптимизаций
        # TODO Добавить сохранение модели с помощью options.optimized_model_filepath
        raise NotImplementedError

    def run_cpu_optimal(self):
        # TODO Шаг 1.4 Реализовать запуск с сохранённой моделью из шага 1.3
        raise NotImplementedError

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
