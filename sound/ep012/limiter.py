import sys, numpy as np, soundfile as sf
from scipy.signal import resample_poly
from scipy.ndimage import maximum_filter1d, uniform_filter1d
x, sr = sf.read(sys.argv[1], dtype='float32'); g_db=float(sys.argv[3]); ceil=10**(-2.0/20)
x = (x*np.float32(10**(g_db/20))).astype(np.float32)
def lim(x, sr4):
    a = np.abs(resample_poly(x,4,1).astype(np.float32))
    env = maximum_filter1d(a, size=int(0.01*sr4)+1)
    g = np.minimum(1.0, ceil/np.maximum(env,1e-9))
    g = -maximum_filter1d(-g, size=int(0.03*sr4))
    g = uniform_filter1d(g, size=int(0.01*sr4))
    g = np.minimum(g, ceil/np.maximum(env,1e-9))
    g4 = g[::4][:len(x)]
    return (x*g4.astype(np.float32)).astype(np.float32)
y = lim(x, sr*4)
y = lim(y, sr*4)
sf.write(sys.argv[2], y, sr, subtype='PCM_24')
