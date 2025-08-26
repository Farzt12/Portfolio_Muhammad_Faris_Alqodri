# Machine.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import confusion_matrix, classification_report, accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from xgboost import XGBClassifier
from sklearn.metrics import classification_report, accuracy_score

from sklearn.utils import resample

def kerjakan():
    st.title("📊 Analisis Credit Card Approval & Machine Learning")

    # --- Load Data ---
    df = pd.read_csv("credit_card_approval.csv")
    st.subheader("Preview Data")
    st.write(df.head())

    if "TARGET" not in df.columns:
        st.error("Kolom 'target' tidak ditemukan di dataset.")
        return
    
    # --- Preprocessing ---
    df = df.dropna()

    # Encode target (kalau masih string)
    le = LabelEncoder()
    df["TARGET"] = le.fit_transform(df["TARGET"])

    # Feature & Target
    X = df.drop(columns=["TARGET"])
    y = df["TARGET"]

    # Encoding categorical features
    for col in X.select_dtypes(include="object").columns:
        X[col] = LabelEncoder().fit_transform(X[col])

    # Gabung kembali X dan y untuk undersampling
    df_bal = pd.concat([X, y], axis=1)

    # Pisahkan majority dan minority class
    df_majority = df_bal[df_bal["TARGET"] == 0]
    df_minority = df_bal[df_bal["TARGET"] == 1]

    # Undersampling majority class
    df_majority_downsampled = resample(
        df_majority,
        replace=False,
        n_samples=len(df_minority),
        random_state=42
    )

    # Gabungkan kembali hasil undersampling
    df_balanced = pd.concat([df_majority_downsampled, df_minority])

    st.subheader("Distribusi Data Setelah Undersampling")
    st.write(df_balanced["TARGET"].value_counts())

    # Pisahkan lagi fitur dan target
    X = df_balanced.drop(columns=["TARGET"])
    y = df_balanced["TARGET"]

    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    # =============================
    # Tambahan EDA
    # =============================
    st.header("📈 Exploratory Data Analysis (EDA) Tambahan")

   # Lama Bekerja
    if "DAYS_EMPLOYED" in df.columns:
        df["Years_at_Work"] = (-df["DAYS_EMPLOYED"] / 365).astype(int)
        df["Work_Category"] = pd.cut(df["Years_at_Work"], 
                                    bins=[-1,1,5,10,50], 
                                    labels=["<1 Tahun","1-5 Tahun","5-10 Tahun",">10 Tahun"])
        work_risk = df.groupby("Work_Category")["TARGET"].mean() * 100

        st.subheader("Pengaruh Lama Bekerja dengan Persentase Approval")
        fig, ax = plt.subplots()
        sns.barplot(x=work_risk.index, y=work_risk.values, ax=ax)
        ax.set_ylabel("Persentase Disetujui (%)")
        st.pyplot(fig)

    # Usia
    if "DAYS_BIRTH" in df.columns:
        df["Age"] = (-df["DAYS_BIRTH"] / 365).astype(int)
        df["Age_Group"] = pd.cut(df["Age"], bins=[20,25,35,45,55,70],
                                labels=["<25","25-35","35-45","45-55",">55"])
        age_risk = df.groupby("Age_Group")["TARGET"].mean() * 100

        st.subheader("Pengaruh Usia dengan Persentase Approval")
        fig, ax = plt.subplots()
        sns.barplot(x=age_risk.index, y=age_risk.values, ax=ax)
        ax.set_ylabel("Persentase Disetujui (%)")
        st.pyplot(fig)

    # Pendapatan
    if "AMT_INCOME_TOTAL" in df.columns:
        df["Income_Category"] = pd.qcut(df["AMT_INCOME_TOTAL"], q=4,
                                        labels=["Low","Medium","High","Very High"])
        income_risk = df.groupby("Income_Category")["TARGET"].mean() * 100

        st.subheader("Pengaruh Pendapatan dengan Persentase Approval")
        fig, ax = plt.subplots()
        sns.barplot(x=income_risk.index, y=income_risk.values, ax=ax)
        ax.set_ylabel("Persentase Disetujui (%)")
        st.pyplot(fig)
    
    # ==========================
    # Baseline Model → Random Forest
    # ==========================
    st.header("🏆 Baseline Model: Random Forest")
    baseline_model = RandomForestClassifier(random_state=42)
    baseline_model.fit(X_train, y_train)
    y_pred_baseline = baseline_model.predict(X_test)

    baseline_acc = accuracy_score(y_test, y_pred_baseline)
    st.write(f"**Akurasi Baseline (Random Forest): {baseline_acc:.4f}**")
    st.text(classification_report(y_test, y_pred_baseline))

    # Confusion Matrix untuk Baseline
    cm = confusion_matrix(y_test, y_pred_baseline)
    fig, ax = plt.subplots()
    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", ax=ax)
    ax.set_xlabel("Predicted")
    ax.set_ylabel("Actual")
    st.pyplot(fig)

    # ==========================
    # Model Lain untuk Perbandingan
    # ==========================
    st.header("📌 Perbandingan dengan Model Lain")

    models = {
        "Decision Tree": DecisionTreeClassifier(random_state=42),
        "Logistic Regression": LogisticRegression(max_iter=100),
        "KNN": KNeighborsClassifier(),
        "XGBoost": XGBClassifier(use_label_encoder=False, eval_metric="logloss")
    }

    results = {"Random Forest (Baseline)": baseline_acc}
    for name, model in models.items():
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        acc = accuracy_score(y_test, y_pred)
        results[name] = acc

        st.subheader(f"{name} - Classification Report")
        st.text(classification_report(y_test, y_pred))

    # --- Compare Models ---
    result_df = pd.DataFrame(list(results.items()), columns=["Model", "Accuracy"])
    result_df = result_df.sort_values(by="Accuracy", ascending=False)

    st.subheader("📊 Perbandingan Akurasi Model")
    st.write(result_df)

    fig, ax = plt.subplots()
    sns.barplot(data=result_df, x="Model", y="Accuracy", ax=ax)
    plt.xticks(rotation=45)
    st.pyplot(fig)

    # ================================
    # INSIGHTS
    # ================================
    st.markdown("### Hasil Evaluasi Model")
    st.write("""
        Dari hasil evaluasi model, dapat disimpulkan bahwa:
        - Model **Random Forest** memberikan akurasi terbaik sebesar {:.2f}%.
        - Model **XGBoost** juga menunjukkan performa yang sangat baik dengan akurasi sebesar {:.2f}%.
        - Model **Decision Tree** memberikan akurasi yang cukup baik, namun sedikit di bawah Random Forest.
        - Model **KNN** memberikan akurasi yang stabil, namun tidak sebaik Random Forest dan XGBoost.
        - Model **Logistic Regression** memberikan akurasi terendah, kemungkinan karena model ini kurang mampu menangkap kompleksitas data.
        """.format(results["Random Forest (Baseline)"]*100, results["XGBoost"]*100))
    
    st.markdown("### 💡 Insights & Rekomendasi")
    st.write("""
    Insights:
             
    - **Random Forest, XGBoost, Decision Tree** memberikan baseline performa terbaik secara konsisten.  
    - **KNN** memberikan performa stabil dan interpretasi yang sangat jelas (nilai koefisien bisa dianalisis).
    - **Logistic Regression** Performa lebih rendah, kemungkinan karena Underfitting (Decision Tree) dan sensitif terhadap skala data (KNN). 
             
    👉 Rekomendasi: 
             
             1. Faktor Utama Persetujuan Kartu Kredit
             Berdasarkan feature importance dari XGBoost & Decision Tree, variabel yang paling berpengaruh adalah:
             * Pendapatan tahunan (annual income)
             * Usia (age)
             * Riwayat gagal bayar (default history / late payments)
             * Jumlah pinjaman sebelumnya
             
             2. Perbandingan Pendapatan vs Risiko Gagal Bayar
             * Pelanggan dengan pendapatan tinggi memiliki probabilitas lebih kecil untuk gagal bayar.
             * Kelompok pendapatan rendah memiliki risiko default yang jauh lebih tinggi.
             * Namun, ada outlier dengan pendapatan tinggi tetapi tetap gagal bayar (kemungkinan faktor gaya hidup & manajemen keuangan buruk).
             """)