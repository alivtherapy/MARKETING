#!/bin/sh
# Install Hunyuan3D-2 (shape + texture) on the ComfyUI pod in its own venv on the container disk.
# Reuses the ComfyUI venv's torch (cu132, matches nvcc 13.2) through a .pth link, so nothing big is downloaded twice.
set -e
CV=/workspace/runpod-slim/ComfyUI/.venv-cu132
cd /opt
[ -d Hunyuan3D-2 ] || git clone --depth 1 https://github.com/Tencent/Hunyuan3D-2.git
python3 -m venv /opt/hy
SP=$(/opt/hy/bin/python -c 'import site;print(site.getsitepackages()[0])')
CSP=$($CV/bin/python -c 'import site;print(site.getsitepackages()[0])')
echo "$CSP" > "$SP/zz_comfy.pth"
P=/opt/hy/bin/pip
$P install -q --upgrade pip wheel setuptools ninja pybind11
$P install -q diffusers transformers accelerate einops omegaconf trimesh pymeshlab pygltflib xatlas \
  opencv-python-headless scikit-image rembg onnxruntime huggingface_hub safetensors
cd /opt/Hunyuan3D-2 && $P install -q -e . --no-deps
export TORCH_CUDA_ARCH_LIST=8.9 MAX_JOBS=32
cd /opt/Hunyuan3D-2/hy3dgen/texgen/custom_rasterizer && /opt/hy/bin/python setup.py install
cd /opt/Hunyuan3D-2/hy3dgen/texgen/differentiable_renderer && /opt/hy/bin/python setup.py install
echo SETUP_DONE
