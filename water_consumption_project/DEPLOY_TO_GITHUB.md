# Deploy This Project to GitHub

Follow these steps to put your **Household Water Consumption Prediction** project on GitHub.

---

## 1. Create a GitHub account (if you don’t have one)

- Go to [https://github.com](https://github.com) and sign up.

---

## 2. Install Git (if needed)

- **Windows:** [https://git-scm.com/download/win](https://git-scm.com/download/win)  
- **Mac:** `xcode-select --install` or install from [git-scm.com](https://git-scm.com)  
- Check: open a terminal and run `git --version`.

---

## 3. Create a new repository on GitHub

1. Log in to GitHub.
2. Click the **+** (top right) → **New repository**.
3. **Repository name:** e.g. `water-consumption-prediction` or `household-water-ml`.
4. **Description (optional):** e.g. `ML project: predict household water consumption with Streamlit dashboard`.
5. Choose **Public**.
6. **Do not** check “Add a README” (you already have one).
7. Click **Create repository**.

---

## 4. Initialize Git and push from your computer

Open a terminal (PowerShell or Command Prompt) and run these commands **from your project folder**:

```bash
# Go to project folder (adjust path if needed)
cd "C:\Users\G Rakesh\Desktop\water_consumption_project"

# Initialize Git
git init

# Add all files (respects .gitignore)
git add .

# First commit
git commit -m "Initial commit: Household Water Consumption Prediction ML project"

# Rename branch to main (if needed)
git branch -M main

# Add your GitHub repo as remote (replace USERNAME and REPO_NAME with yours)
git remote add origin https://github.com/USERNAME/REPO_NAME.git

# Push to GitHub
git push -u origin main
```

**Replace:**

- `USERNAME` → your GitHub username  
- `REPO_NAME` → the repository name you chose (e.g. `water-consumption-prediction`)

**Example:**

```bash
git remote add origin https://github.com/rakesh-dev/water-consumption-prediction.git
git push -u origin main
```

---

## 5. If GitHub asks for login

- **HTTPS:** GitHub may ask for username + **Personal Access Token** (not your password).  
  Create a token: GitHub → **Settings** → **Developer settings** → **Personal access tokens** → **Generate new token**. Give it “repo” scope and use it as the password when Git asks.
- **SSH:** If you use SSH keys, use the SSH URL instead:  
  `git@github.com:USERNAME/REPO_NAME.git`

---

## 6. After pushing

- Refresh your repo page on GitHub; you should see all project files.
- Share the repo link (e.g. `https://github.com/USERNAME/water-consumption-prediction`) in your resume or portfolio.
- For future changes:
  ```bash
  git add .
  git commit -m "Describe your change"
  git push
  ```

---

## 7. Optional: Add a short repo description

On the GitHub repo page, click the **⚙️** next to “About” and add:

- **Description:** e.g. `Predict household water consumption using Linear Regression, Decision Tree, Random Forest. Streamlit dashboard.`
- **Topics:** e.g. `machine-learning`, `python`, `streamlit`, `regression`, `water-consumption`

---

## 8. If your dataset is very large

If `data/dataset.csv` is large (e.g. > 100 MB), GitHub may reject the push. Then:

1. Open `.gitignore` in the project.
2. Uncomment the line: `# data/dataset.csv` → `data/dataset.csv`
3. In the README, add a line like: “Place your `dataset.csv` in the `data/` folder (see PROJECT_REPORT.md for format).”

Then run again:

```bash
git add .
git commit -m "Initial commit"
git push -u origin main
```

Your project will be on GitHub; others can clone the code and add their own dataset.
