import numpy as np

npz_path = "./1920_1080_params.npz"
params = np.load(npz_path)

rms, K, D = params["rms"], params["K"], params["D"]

print("RMS:", rms, ",dtype=", rms.dtype)
print("K:", K, ",dtype=", K.dtype)
print("D:", D, ",dtype=", D.dtype)
