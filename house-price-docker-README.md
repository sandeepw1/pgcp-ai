# House price prediction: containerized ML pipeline

| Push to | Workflow | What happens |
|---|---|---|
| `training` | train.yml | Trains the model in a container, uploads the model artifact, builds and pushes `ghcr.io/<owner>/house-price-model` |
| `main` | predict.yml | Pulls that image and predicts on `data/predict/input.csv`, uploads `predictions.csv` |

## Local test
    pip install -r requirements.txt
    python src/make_sample_data.py
    docker build -f Dockerfile.train -t house-price-trainer .
    mkdir -p models && docker run --rm -v "$PWD/models:/app/models" house-price-trainer
    docker build -f Dockerfile.predict -t house-price-model .
    docker run --rm -v "$PWD/data/predict:/data" house-price-model
Put your file at data/train/housing.csv, replacing the sample one.
Make sure it matches what train.py expects:
The target column is named price.
The feature columns are sqft, bedrooms, bathrooms, age_years, location_score, or you edit the FEATURES list in src/train.py to match your own columns.
