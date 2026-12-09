# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt
# import seaborn as sns
# from sklearn.model_selection import train_test_split
# from sklearn.preprocessing import StandardScaler, LabelEncoder
# from sklearn.ensemble import RandomForestClassifier
# from sklearn.metrics import classification_report, roc_auc_score

# # 1. Məlumat dəstinin yüklənməsi və ilkin yoxlanış
# df = pd.read_csv('bank_churn_data.csv')
# print("Məlumat dəstinin ölçüsü:", df.shape)
# print("Boş dəyərlərin sayı:\n", df.isnull().sum())

# # 2. Kəşfiyyat xarakterli data analizi (EDA) və Vizuallaşdırma
# sns.set_theme(style="whitegrid")

# plt.figure(figsize=(8, 5))
# sns.countplot(x='Geography', hue='Exited', data=df, palette='viridis')
# plt.title('Şəhərlər üzrə müştəri itkisinin paylanması')
# plt.xlabel('Şəhər')
# plt.ylabel('Müştəri sayı')
# plt.legend(title='Status', labels=['Qalan müştəri (0)', 'Gedən müştəri (1)'])
# plt.savefig('churn_by_city.png', dpi=300, bbox_inches='tight')
# plt.close()

# plt.figure(figsize=(8, 5))
# sns.boxplot(x='Exited', y='Age', data=df, palette='Set2')
# plt.title('Yaş göstəricisinin müştəri itkisinə təsiri')
# plt.xlabel('Müştəri statusu (0 = Qalıb, 1 = Gedib)')
# plt.ylabel('Yaş')
# plt.savefig('age_vs_churn.png', dpi=300, bbox_inches='tight')
# plt.close()

# # 3. Yeni əlamətlərin yaradılması (Feature Engineering) və İlkin emal
# df_model = df.drop(['CustomerId'], axis=1)
# df_model['BalanceSalaryRatio'] = df_model['Balance'] / (df_model['EstimatedSalary'] + 1)
# df_model['TenureByAge'] = df_model['Tenure'] / (df_model['Age'] + 1)

# le = LabelEncoder()
# df_model['Gender'] = le.fit_transform(df_model['Gender'])
# df_model = pd.get_dummies(df_model, columns=['Geography'], drop_first=True)

# X = df_model.drop('Exited', axis=1)
# y = df_model['Exited']

# X_train, X_test, y_train, y_test = train_test_split(
#     X, y, test_size=0.2, random_state=42, stratify=y
# )

# scaler = StandardScaler()
# X_train_scaled = scaler.fit_transform(X_train)
# X_test_scaled = scaler.transform(X_test)

# # 4. Modelin öyrədilməsi və qiymətləndirilməsi
# model = RandomForestClassifier(
#     n_estimators=200,
#     max_depth=10,
#     random_state=42,
#     class_weight='balanced'
# )
# model.fit(X_train_scaled, y_train)

# y_pred = model.predict(X_test_scaled)
# y_prob = model.predict_proba(X_test_scaled)[:, 1]
# roc_auc = roc_auc_score(y_test, y_prob)

# print("\n--- Modelin Qiymətləndirmə Nəticələri ---")
# print(classification_report(y_test, y_pred))
# print(f"ROC-AUC Göstəricisi: {roc_auc:.4f}")

# # 5. Ən vacib faktorların qrafiki
# importances = pd.Series(model.feature_importances_, index=X.columns).sort_values(ascending=False)
# plt.figure(figsize=(10, 6))
# importances.plot(kind='bar', color='#1f77b4')
# plt.title('Müştəri itkisinə təsir edən əsas faktorlar')
# plt.xlabel('Göstəricilər')
# plt.ylabel('Əhəmiyyət dərəcəsi')
# plt.xticks(rotation=45, ha='right')
# plt.savefig('feature_importance.png', dpi=300, bbox_inches='tight')
# plt.close()





import pyotp as pp
print(pp.TOTP("MGYNY2BDR3PIRKWM").now())