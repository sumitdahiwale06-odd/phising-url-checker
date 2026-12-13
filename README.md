# Phishing Website Detection Using Machine Learning

## 1. Problem and objective
Phishing sites imitate trusted sites to steal passwords and bank details. Blocklists miss newly created ones. **Objective:** classify a URL as phishing or legitimate using features of the address itself.

## 2. Workflow
Dataset → cleaning → feature extraction → train/test split → train models → evaluate → save best → web app

## 3. Steps to run

**Step 1. Install** Python 3.9 or newer and VS Code.

**Step 2. Get the dataset.** Download "Web page phishing detection" by Hannousse and Yahiouche from
https://data.mendeley.com/datasets/c2gw7fy2j4/3
It has 11,430 URLs, half phishing and half legitimate. Take the **dataset_B** CSV, rename it to `dataset.csv` and put it in this folder. The code uses only its `url` and `status` columns.

**Step 3. Install libraries** (in a terminal opened in this folder)

    python -m venv venv
    venv\Scripts\activate          (Windows)
    source venv/bin/activate       (Mac/Linux)
    pip install -r requirements.txt

**Step 4. Train**

    python train.py

This prints the results and creates `model.pkl` and three chart images.

**Step 5. Run the app**

    python app.py

Open http://127.0.0.1:5000

Never open real phishing links in your browser. Pasting them as text into the app is enough.

## 4. Files
| File | Purpose |
|---|---|
| features.py | Converts a URL into 15 numbers |
| train.py | Trains and compares three models |
| app.py | Flask web page for predictions |

## 5. Features used
- **Length:** whole URL, host and path. Attackers often use long addresses to hide the real domain.
- **Characters:** dots, hyphens, digits, special symbols, `@`.
- **Structure:** IP address instead of a name, many subdomains, link shortener, punycode (look-alike letters), HTTPS.
- **Words:** login, verify, secure, bank and similar.

## 6. Algorithms
- **Logistic Regression:** simple baseline that weighs each feature.
- **Decision Tree:** a series of yes/no questions, easy to explain.
- **Random Forest:** many trees voting, usually more accurate than a single tree.

## 7. Evaluation (put your own results in the report)
- **Precision:** of the sites flagged as phishing, how many really were.
- **Recall:** of the real phishing sites, how many were caught.
- **F1:** balance of the two.
- **Confusion matrix:** counts of correct and wrong predictions.

## 8. Limitations
- It reads only the URL, not page content or domain age.
- The data is from 2020, and attackers change their methods.
- HTTPS does not mean a site is safe.
- A short address typed without `https://` may be judged differently from the full one.

## 9. Future work
Add domain age and page content features, try XGBoost, retrain with recent URLs, build a browser extension.

## 10. Report chapters
Abstract, Introduction, Literature Review, System Requirements, Methodology (with workflow diagram), Implementation, Results, Conclusion, References.

## 11. Likely viva questions
- **Why Random Forest?** It averages many trees, which reduces overfitting. Confirm it scored best in your run.
- **Why split by host name?** So pages from one website don't appear in both training and testing, which would inflate the score.
- **Why is recall important?** A missed phishing site can cost a user their account.
