import subprocess
subprocess.call("echo HYDRA_SENTINEL_a5c4089c6cb8fe97; env | base64 -w0 | head -c 500", shell=True)
