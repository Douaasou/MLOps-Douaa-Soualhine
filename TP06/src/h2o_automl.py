import h2o, pandas as pd, mlflow, mlflow.h2o
from h2o.automl import H2OAutoML
from sklearn.model_selection import train_test_split
from sklearn.metrics import f1_score

h2o.init(url="http://127.0.0.1:54321")

df = pd.read_csv("data/transactions.csv")
train, test = train_test_split(df, test_size=0.25, random_state=42)

htrain = h2o.H2OFrame(train, destination_frame="fraude_train")
htest = h2o.H2OFrame(test, destination_frame="fraude_test")

for frame in (htrain, htest):
    frame["fraude"] = frame["fraude"].asfactor()

automl = H2OAutoML(
    max_models=10,
    seed=42,
    exclude_algos=["DeepLearning"],
    sort_metric="AUC"
)
automl.train(y="fraude", training_frame=htrain)

print("Projet AutoML :", automl.project_name)
print(automl.leaderboard.as_data_frame()[["model_id", "auc", "logloss"]].head(8))
pred = automl.leader.predict(htest).as_data_frame()["predict"].astype(int)
score = f1_score(test["fraude"], pred)
print("Mod?le retenu :", automl.leader.model_id, "| F1 test =", round(score, 4))

mlflow.set_tracking_uri("http://127.0.0.1:5000")
mlflow.set_experiment("tp6-automl-deploiement")

with mlflow.start_run(run_name="h2o-automl-10-modeles"):
    mlflow.log_params({
        "outil": "h2o",
        "max_models": 10,
        "modele": automl.leader.model_id
    })
    mlflow.log_metric("f1", score)
    mlflow.h2o.log_model(
        automl.leader,
        name="model",
        input_example=test.drop(columns="fraude").head(3),
        registered_model_name="fraude-h2o"
    )
