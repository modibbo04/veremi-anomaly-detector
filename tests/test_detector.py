from src.detector import V2XMessage, ZeroShotDetector


def test_detects_speed_anomaly():
    d = ZeroShotDetector(speed_threshold=30)
    result = d.score(V2XMessage("v1", 1.0, (0, 0), 80.0, 90.0))
    assert result.label == "anomaly"
    assert result.score >= 0.5
