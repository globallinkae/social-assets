"""Find the device screen quad in a batch-3 Instagram image (bezel colour flood)."""
import sys, cv2, numpy as np
def quad(path, seed, thr=22):
    im = cv2.imread(path); h, w = im.shape[:2]
    sx, sy = seed
    bez = np.array([35, 18, 11], float)  # BGR of the device bezel
    d = np.linalg.norm(im.astype(float) - bez, axis=2)
    m = (d > thr).astype(np.uint8)
    n, lab = cv2.connectedComponents(m, connectivity=4)
    comp = (lab == lab[sy, sx]).astype(np.uint8) * 255
    comp = cv2.morphologyEx(comp, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    cs, _ = cv2.findContours(comp, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    c = max(cs, key=cv2.contourArea); hull = cv2.convexHull(c)
    pts = hull.reshape(-1, 2).astype(float)
    s = pts.sum(1); df = pts[:, 0] - pts[:, 1]
    tl, br = pts[s.argmin()], pts[s.argmax()]; tr, bl = pts[df.argmax()], pts[df.argmin()]
    return np.array([tl, tr, br, bl]), cv2.contourArea(c), comp
if __name__ == '__main__':
    q, a, comp = quad(sys.argv[1], (int(sys.argv[2]), int(sys.argv[3])))
    print(q.round(1).tolist(), a); cv2.imwrite(sys.argv[4], comp)
