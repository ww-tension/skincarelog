# === Stage 26: Аномальные значения ===
# Project: SkinCareLog
import statistics
import datetime

class SkincareAnomalyDetector:
    def __init__(self, field_name, values):
        self.field_name = field_name
        self.values = list(values)

    def _clean(self):
        cleaned = []
        for v in self.values:
            if isinstance(v, str):
                try:
                    cleaned.append(float(v))
                except ValueError:
                    continue
            elif isinstance(v, (int, float)):
                cleaned.append(float(v))
        return cleaned

    def _summary(self):
        data = self._clean()
        if not data:
            return None
        q1 = statistics.quantiles(data, n=4)[0]
        q3 = statistics.quantiles(data, n=4)[2]
        iqr = q3 - q1
        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr
        return {
            'field_name': self.field_name,
            'count': len(data),
            'mean': statistics.mean(data),
            'median': statistics.median(data),
            'min': min(data),
            'max': max(data),
            'q1': q1,
            'q3': q3,
            'iqr': iqr,
            'lower_bound': lower,
            'upper_bound': upper,
        }

    def detect(self):
        data = self._clean()
        if len(data) < 4:
            return {'field_name': self.field_name, 'anomalies': [], 'reason': 'insufficient_data'}
        bounds = self._summary()
        anomalies = []
        for i, v in enumerate(data):
            if v < bounds['lower_bound'] or v > bounds['upper_bound']:
                anomalies.append({'index': i, 'value': v, 'method': 'iqr'})
        return {
            'field_name': self.field_name,
            'anomalies': anomalies,
            'summary': bounds,
        }


if __name__ == '__main__':
    sample = [25.5, 26.1, 25.8, 24.9, 26.3, 25.2, 26.0, 25.7, 24.8, 26.2, 25.9, 99.9, 25.4, 26.5]
    detector = SkincareAnomalyDetector('open_date', sample)
    result = detector.detect()
    print('Field:', result['field_name'])
    print('Anomalies:', result['anomalies'])
    print('Bounds:', result['summary']['lower_bound'], result['summary']['upper_bound'])
