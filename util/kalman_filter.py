import numpy as np
from scipy.linalg import sqrtm

class KalmanFilter:
    def __init__(self, dt=0.1, future_dt=2):
        """Kalman filtresi için başlangıç ayarları."""
        self.dt = dt
        self.future_dt = future_dt
        self.x_est = np.array([[0.0], [0.0], [0.0], [0.0]])  # (x, y, vx, vy)
        self.p_est = np.eye(4) * 1  # Başlangıç hata kovaryansı
        self.Q = np.eye(4) * 0.01  # Süreç gürültüsü azaltıldı
        self.R = np.eye(2) * 2     # Ölçüm gürültüsü azaltıldı

    def state_transition(self, x, delta_t=None):
        """Durum geçiş fonksiyonu (F)"""
        if delta_t is None:
            delta_t = self.dt
        F = np.array([
            [1, 0, delta_t, 0],
            [0, 1, 0, delta_t],
            [0, 0, 1, 0],
            [0, 0, 0, 1]
        ])
        return F @ x

    def measurement_function(self, x):
        """Ölçüm fonksiyonu"""
        return x[:2]

    def update(self, z):
        """Kalman filtresi güncellemesi"""
        x_pred, p_pred = self.cubature_prediction(self.x_est, self.p_est)
        x_upd, p_upd = self.cubature_update(x_pred, p_pred, z)
        self.x_est, self.p_est = x_upd, p_upd
        return self.x_est

    def cubature_prediction(self, x_est, p_est):
        """Durum tahmini"""
        sigma_points = self.compute_sigma_points(x_est, p_est)
        X_pred = np.array([self.state_transition(sigma) for sigma in sigma_points.T]).T
        x_pred = np.mean(X_pred, axis=1, keepdims=True)
        X_diff = X_pred - x_pred
        P_pred = (X_diff @ X_diff.T) / X_pred.shape[1] + self.Q
        return x_pred, P_pred

    def cubature_update(self, x_pred, p_pred, z):
        """Ölçüm güncellemesi"""
        sigma_points = self.compute_sigma_points(x_pred, p_pred)
        Z = np.array([self.measurement_function(sigma) for sigma in sigma_points.T]).T
        z_pred = np.mean(Z, axis=1, keepdims=True)
        Z_diff = Z - z_pred
        X_diff = sigma_points - x_pred
        P_zz = (Z_diff @ Z_diff.T) / Z.shape[1] + self.R
        P_xz = (X_diff @ Z_diff.T) / Z.shape[1]
        K = P_xz @ np.linalg.inv(P_zz)
        x_upd = x_pred + K @ (z - z_pred)
        P_upd = p_pred - K @ P_zz @ K.T
        return x_upd, P_upd

    def compute_sigma_points(self, x, P):
        """Sigma noktalarını oluştur"""
        n = x.shape[0]
        sqrt_P = sqrtm(n * P)
        
        sigma_points = np.zeros((n, 2 * n))
        for i in range(n):
            sigma_points[:, i] = (x.flatten() + sqrt_P[:, i])
            sigma_points[:, i + n] = (x.flatten() - sqrt_P[:, i])

        return sigma_points

    def predict_future(self):
        """Gelecekteki durumu tahmin et"""
        return self.state_transition(self.x_est, self.future_dt)

