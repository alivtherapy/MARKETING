"""Image -> textured GLB with Hunyuan3D-2 (run inside the pod with /opt/hy/bin/python).
Usage: python hy3d.py OUTDIR name=path [name=path ...]
Licence note: Tencent Hunyuan3D-2 Community Licence (commercial use OK under 1M MAU; not licensed in EU/UK/KR)."""
import sys, os, time
from PIL import Image
from hy3dgen.rembg import BackgroundRemover
from hy3dgen.shapegen import Hunyuan3DDiTFlowMatchingPipeline, FloaterRemover, DegenerateFaceRemover, FaceReducer
from hy3dgen.texgen import Hunyuan3DPaintPipeline

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
jobs = [a.split("=", 1) for a in sys.argv[2:]]
rm = BackgroundRemover()
shape = Hunyuan3DDiTFlowMatchingPipeline.from_pretrained("tencent/Hunyuan3D-2")
paint = Hunyuan3DPaintPipeline.from_pretrained("tencent/Hunyuan3D-2")
for name, path in jobs:
    t = time.time()
    img = rm(Image.open(path).convert("RGB"))
    img.save(f"{out}/{name}_cut.png")
    mesh = shape(image=img, num_inference_steps=30, octree_resolution=380)[0]
    mesh = FloaterRemover()(mesh)
    mesh = DegenerateFaceRemover()(mesh)
    mesh = FaceReducer()(mesh, max_facenum=40000)
    mesh = paint(mesh, image=img)
    mesh.export(f"{out}/{name}.glb")
    print(name, "ok", round(time.time() - t), "s", flush=True)
print("ALL_DONE", flush=True)
