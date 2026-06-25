# veremi-anomaly-detector

**VeReMi Zero-Shot Architecture** inspired anomaly detection for vehicular (V2X) network messages. Detect position and speed spoofing attacks without labeled training data.

Inspired by research on vehicular network security and zero-shot attack detection architectures.

## Features

- Zero-shot anomaly scoring for V2X messages
- Position jump and speed inconsistency detection
- FastAPI REST service
- Docker deployment ready

## Quick Start

```bash
pip install -r requirements.txt
uvicorn src.api:app --reload
```

## API

```bash
curl -X POST localhost:8000/v1/detect \
  -H 'Content-Type: application/json' \
  -d '{"vehicle_id":"v1","timestamp":1.0,"position":[0,0],"speed":80,"heading":90}'
```

## License

MIT
