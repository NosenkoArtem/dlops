import torch

from src.config import config
from src.model import Segmenter


class OnnxExporter:
    def __init__(self, config):
        ## Шаг 1 - Обьявим модель и параметры
        self.device = torch.device('cpu')
        self.model = Segmenter(
            num_classes=3,
            embedding_dim=256,
        )
        self.model.to(self.device)
        self.model = self.model.eval()
        self.input_h = config.input_h
        self.input_w = config.input_w
        self.error_log = config.error_log
        self.output_path = config.output_dir

    def trace_export(self):
        ## TODO Шаг 2 - Сделаем базовый экспорт с помощью torch.jit.trace (нужно отладить экспорт)
        t = torch.ones(1, 3, self.input_h, self.input_w).to(self.device)
        with torch.no_grad():
            self.model(t)  # Проверим, что обычный forward pass проходит
            try:
                traced_model = torch.jit.trace(self.model, t, check_inputs=[(t,)])
            except Exception as e:  # Запишем ошибку torch.jit.trace для удобства анализа
                with open(self.error_log, "w") as error_log:
                    error_log.write(str(e))
                    error_log.close()
                print(f"Error in JIT model convertion, check log in {self.error_log}")
                raise

        return traced_model

    def generalized_trace_export(self):
        ## TODO Шаг 3 - Сделаем экспорт с помощью torch.jit.trace c проверкой на другие размерности входов (нужно отладить экспорт)
        t = torch.ones(1, 3, self.input_h, self.input_w).to(self.device)
        with torch.no_grad():
            inputs_to_check = [
                (
                    torch.ones(
                        1,
                        3,
                        int(self.input_h * scale),
                        int(self.input_w * scale),
                        device=self.device,
                    ),
                )
                for scale in [0.5, 1, 1.5, 2]
            ]
            try:
                traced_model = torch.jit.trace(self.model, t, check_inputs=inputs_to_check)
            except Exception as e:  # Запишем ошибку torch.jit.trace для удобства анализа
                with open(self.error_log, "w") as error_log:
                    error_log.write(str(e))
                    error_log.close()
                print(f"Error in JIT model convertion, check log in {self.error_log}")
                raise

        return traced_model

    def onnx_export(self):
        ## TODO Шаг 4 - Сделаем базовый экспорт с помощью onnx (нужно отладить экспорт)
        try:
            with torch.no_grad():
                t = torch.ones(1, 3, self.input_h, self.input_w).to(self.device)
                torch.onnx.export(self.model, t, self.output_path, opset_version=11)
        except Exception as e:
            with open(self.error_log, "w") as error_log:
                error_log.write(str(e))
                error_log.close()
            print(f"Error in ONNX model convertion, check log in {self.error_log}")
            raise

    def onnx_export_with_names(self):
        ## TODO Шаг 5 - Сделаем экспорт с помощью onnx с присваивание названия входной и выходной ноде
        t = torch.ones(1, 3, self.input_h, self.input_w).to(self.device)
        try:
            with torch.no_grad():
                torch.onnx.export(
                    self.model,
                    t,
                    self.output_path,
                    opset_version=11,
                    input_names=["input"],
                    output_names=["output"],
                )
        except Exception as e:
            with open(self.error_log, "w") as error_log:
                error_log.write(str(e))
            print(f"Error in ONNX model convertion, check log in {self.error_log}")
            raise

    def onnx_export_dynamic(self):
        ## TODO Шаг 6 - Сделаем экспорт с помощью onnx с динамическим batch_size и input_h,w
        t = torch.ones(1, 3, self.input_h, self.input_w).to(self.device)
        dynamic_axes = {
            "input": {0: "batch_size", 2: "input_h", 3: "input_w"},
            "output": {0: "batch_size", 2: "output_h", 3: "output_w"},
        }
        try:
            with torch.no_grad():
                torch.onnx.export(
                    self.model,
                    t,
                    self.output_path,
                    opset_version=11,
                    input_names=["input"],
                    output_names=["output"],
                    dynamic_axes=dynamic_axes,
                )
        except Exception as e:
            with open(self.error_log, "w") as error_log:
                error_log.write(str(e))
            print(f"Error in ONNX model convertion, check log in {self.error_log}")
            raise


if __name__ == "__main__":
    exporter = OnnxExporter(config)

    export_steps = [
        ("trace_export", exporter.trace_export),
        ("generalized_trace_export", exporter.generalized_trace_export),
        ("onnx_export", exporter.onnx_export),
        ("onnx_export_with_names", exporter.onnx_export_with_names),
        ("onnx_export_dynamic", exporter.onnx_export_dynamic),
    ]

    for step_name, export_step in export_steps:
        export_step()
        print(f"{step_name}: success")
