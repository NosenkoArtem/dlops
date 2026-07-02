from catboost import CatBoostRegressor

train_data = [[1, 4, 5, 6], [4, 5, 6, 7], [30, 40, 50, 60]]

train_labels = [10, 20, 30]
model = CatBoostRegressor(
    iterations=2,
    learning_rate=1,
    depth=2,
)
model.fit(train_data, train_labels)
model.save_model("model.cbm")
