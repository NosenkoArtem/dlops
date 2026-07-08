from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings

from src.constants import PROJECT_PATH


class ExportConfig(BaseSettings):
    output_dir: Path = Field(
        PROJECT_PATH / "exported_model.onnx", description="Directory to save the model"
    )
    optim_dir: Path = Field(
        PROJECT_PATH / "optimized_model.onnx", description="Directory to save the optimized model"
    )
    profile_dir: Path = Field(
        PROJECT_PATH / "onnxruntime_profiles", description="Directory for profile reports"
    )
    use_gpu: bool = Field(False, description="Use gpu or not")
    error_log: Path = Field(PROJECT_PATH / "error_log.json", description="Torch jit trace error log")
    input_h: int = Field(512, description="Height of input")
    input_w: int = Field(512, description="Width of input")
    profile_iters: int = Field(25, description="How many times run model for profiling")
    seed: int = Field(42, description="Random seed for reproducibility")


config = ExportConfig()
