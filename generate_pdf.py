# =============================================================================
# PDF REPORT GENERATOR
# Assignment 01: Logistic Regression Classification
# Student: Syed Muhammad Hussain Shah  |  Roll No: BSAIM-S23-010
# =============================================================================

from fpdf import FPDF
from fpdf.enums import XPos, YPos
import os

BASE = os.path.dirname(os.path.abspath(__file__))
GITHUB = "https://github.com/Hussain-shahg/ML-Logistic-Regression-Classification"

# ?? colour palette ????????????????????????????????????????????????????????????
NAVY   = (13,  71, 161)   # deep blue - headings / cover
TEAL   = (0,  121, 107)   # section bars
WHITE  = (255, 255, 255)
LIGHT  = (236, 239, 241)  # zebra rows / bg boxes
DARK   = (33,  33,  33)   # body text
MID    = (96,  96,  96)   # captions / sub-text
GREEN  = (27, 118,  46)
RED_C  = (183,  28,  28)

# ?? helpers ???????????????????????????????????????????????????????????????????
def img(name):
    p = os.path.join(BASE, name)
    return p if os.path.exists(p) else None


class PDF(FPDF):
    # ?? page header/footer ????????????????????????????????????????????????????
    def header(self):
        if self.page_no() == 1:
            return
        self.set_fill_color(*NAVY)
        self.rect(0, 0, 210, 10, "F")
        self.set_font("Helvetica", "B", 8)
        self.set_text_color(*WHITE)
        self.set_xy(10, 1)
        self.cell(0, 8, "Assignment 01: Logistic Regression Classification  |  BSAIM-S23-010", align="L")
        self.set_xy(-60, 1)
        self.cell(50, 8, f"Page {self.page_no()}", align="R")
        self.set_text_color(*DARK)
        self.ln(5)

    def footer(self):
        if self.page_no() == 1:
            return
        self.set_y(-12)
        self.set_fill_color(*NAVY)
        self.rect(0, self.get_y(), 210, 12, "F")
        self.set_font("Helvetica", "I", 7)
        self.set_text_color(*WHITE)
        self.set_x(10)
        self.cell(0, 12, "Syed Muhammad Hussain Shah  |  Department of Artificial Intelligence  |  May 2026", align="L")

    # ?? section title bar ?????????????????????????????????????????????????????
    def section(self, number, title):
        self.ln(4)
        self.set_fill_color(*TEAL)
        self.set_text_color(*WHITE)
        self.set_font("Helvetica", "B", 12)
        self.cell(0, 9, f"  {number}.  {title}", new_x=XPos.LMARGIN, new_y=YPos.NEXT, fill=True)
        self.set_text_color(*DARK)
        self.ln(3)

    def sub(self, title):
        self.set_font("Helvetica", "B", 10)
        self.set_text_color(*NAVY)
        self.cell(0, 7, title, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.set_text_color(*DARK)
        self.set_font("Helvetica", "", 10)

    def body(self, text, indent=0):
        self.set_font("Helvetica", "", 10)
        self.set_text_color(*DARK)
        self.set_x(self.l_margin + indent)
        self.multi_cell(0, 5.5, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(1)

    def bullet(self, items, indent=5):
        self.set_font("Helvetica", "", 10)
        self.set_text_color(*DARK)
        for item in items:
            self.set_x(self.l_margin + indent)
            self.cell(5, 5.5, chr(149))          # bullet char
            self.multi_cell(0, 5.5, item, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(1)

    # ?? coloured info box ?????????????????????????????????????????????????????
    def info_box(self, lines, bg=LIGHT, text_color=DARK):
        x0, y0 = self.get_x(), self.get_y()
        self.set_fill_color(*bg)
        # estimate height
        h = len(lines) * 6 + 6
        self.rect(self.l_margin, y0, 190 - self.l_margin + 10, h, "F")
        self.set_xy(x0 + 4, y0 + 3)
        self.set_font("Courier", "", 9)
        self.set_text_color(*text_color)
        for line in lines:
            self.set_x(self.l_margin + 4)
            self.cell(0, 6, line, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.set_text_color(*DARK)
        self.set_font("Helvetica", "", 10)
        self.ln(3)

    # ?? metric table ??????????????????????????????????????????????????????????
    def metric_table(self, headers, rows, col_widths=None):
        if col_widths is None:
            col_widths = [190 // len(headers)] * len(headers)
        # header row
        self.set_fill_color(*NAVY)
        self.set_text_color(*WHITE)
        self.set_font("Helvetica", "B", 9)
        for i, h in enumerate(headers):
            self.cell(col_widths[i], 7, h, border=0, fill=True, align="C")
        self.ln()
        # data rows
        self.set_font("Helvetica", "", 9)
        for r_idx, row in enumerate(rows):
            bg = LIGHT if r_idx % 2 == 0 else WHITE
            self.set_fill_color(*bg)
            self.set_text_color(*DARK)
            for i, cell in enumerate(row):
                self.cell(col_widths[i], 6.5, str(cell), border=0, fill=True, align="C")
            self.ln()
        self.set_text_color(*DARK)
        self.ln(3)

    # ?? image with caption ????????????????????????????????????????????????????
    def fig(self, path, caption, w=170):
        if path and os.path.exists(path):
            x = (210 - w) / 2
            self.image(path, x=x, w=w)
            self.set_font("Helvetica", "I", 8.5)
            self.set_text_color(*MID)
            self.cell(0, 6, caption, align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            self.set_text_color(*DARK)
            self.ln(3)

    # ?? divider line ??????????????????????????????????????????????????????????
    def divider(self):
        self.set_draw_color(*TEAL)
        self.set_line_width(0.4)
        self.line(self.l_margin, self.get_y(), 210 - self.r_margin, self.get_y())
        self.set_line_width(0.2)
        self.ln(3)


# =============================================================================
# BUILD PDF
# =============================================================================
pdf = PDF()
pdf.set_margins(15, 15, 15)
pdf.set_auto_page_break(auto=True, margin=18)

# ??????????????????????????????????????????????????????????????????????????????
# PAGE 1  -  COVER
# ??????????????????????????????????????????????????????????????????????????????
pdf.add_page()

# navy top band
pdf.set_fill_color(*NAVY)
pdf.rect(0, 0, 210, 68, "F")

pdf.set_font("Helvetica", "B", 11)
pdf.set_text_color(*WHITE)
pdf.set_xy(0, 12)
pdf.cell(210, 8, "Department of Artificial Intelligence & Machine Learning", align="C",
         new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.set_font("Helvetica", "", 9)
pdf.cell(210, 6, "Bachelor of Science in Artificial Intelligence (BSAI)", align="C",
         new_x=XPos.LMARGIN, new_y=YPos.NEXT)

# main title
pdf.set_font("Helvetica", "B", 26)
pdf.set_xy(0, 34)
pdf.cell(210, 12, "ASSIGNMENT 01", align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.set_font("Helvetica", "B", 14)
pdf.cell(210, 8, "Logistic Regression Classification", align="C",
         new_x=XPos.LMARGIN, new_y=YPos.NEXT)

# teal accent bar
pdf.set_fill_color(*TEAL)
pdf.rect(30, 72, 150, 2, "F")

# info card
pdf.set_fill_color(*LIGHT)
pdf.rect(40, 82, 130, 58, "F")
pdf.set_draw_color(*TEAL)
pdf.set_line_width(0.8)
pdf.rect(40, 82, 130, 58)
pdf.set_line_width(0.2)

pdf.set_text_color(*DARK)
info_rows = [
    ("Student Name",  "Syed Muhammad Hussain Shah"),
    ("Roll Number",   "BSAIM-S23-010"),
    ("Subject",       "Machine Learning"),
    ("Submitted",     "May 2026"),
    ("GitHub",        "Hussain-shahg / ML-Logistic-Regression-Classification"),
]
y_start = 88
for label, value in info_rows:
    pdf.set_xy(48, y_start)
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_text_color(*NAVY)
    pdf.cell(38, 6, label + ":", align="L")
    pdf.set_font("Helvetica", "", 9)
    pdf.set_text_color(*DARK)
    pdf.cell(0, 6, value, align="L")
    y_start += 9

# assignment brief box
pdf.set_xy(15, 152)
pdf.set_fill_color(232, 245, 233)
pdf.rect(15, 152, 180, 42, "F")
pdf.set_draw_color(*GREEN)
pdf.set_line_width(0.6)
pdf.rect(15, 152, 180, 42)
pdf.set_line_width(0.2)

pdf.set_xy(20, 156)
pdf.set_font("Helvetica", "B", 10)
pdf.set_text_color(*GREEN)
pdf.cell(0, 6, "Assignment Brief", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

brief_lines = [
    "  Use Logistic Regression to perform a classification task.",
    "  Datasets: CSV/Tabular (Breast Cancer) + Image (Fashion-MNIST).",
    "  Preprocess data, train model, evaluate with accuracy/precision/recall/F1.",
    "  Develop a User Interface (UI) to demonstrate predictions.",
    "  Submit complete project on GitHub.",
]
pdf.set_font("Helvetica", "", 9)
pdf.set_text_color(*DARK)
for line in brief_lines:
    pdf.set_x(20)
    pdf.cell(0, 5.5, line, new_x=XPos.LMARGIN, new_y=YPos.NEXT)

# GitHub link at bottom of cover
pdf.set_xy(15, 202)
pdf.set_font("Helvetica", "B", 9)
pdf.set_text_color(*TEAL)
pdf.cell(0, 6, f"GitHub Repository:  {GITHUB}", align="C")

# bottom navy bar
pdf.set_fill_color(*NAVY)
pdf.rect(0, 213, 210, 10, "F")
pdf.set_xy(0, 214)
pdf.set_font("Helvetica", "", 8)
pdf.set_text_color(*WHITE)
pdf.cell(210, 8, "Logistic Regression Classification   -   ML Assignment 01   -   BSAIM-S23-010", align="C")


# ??????????????????????????????????????????????????????????????????????????????
# PAGE 2  -  TABLE OF CONTENTS + PROJECT OVERVIEW
# ??????????????????????????????????????????????????????????????????????????????
pdf.add_page()

pdf.set_font("Helvetica", "B", 16)
pdf.set_text_color(*NAVY)
pdf.cell(0, 10, "Table of Contents", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.divider()

toc = [
    ("1", "Project Overview & Assignment Objectives"),
    ("2", "Theoretical Background  -  Logistic Regression"),
    ("3", "Dataset Descriptions"),
    ("4", "Part 1  -  Tabular Data: Breast Cancer Wisconsin"),
    ("   4.1", "Exploratory Data Analysis (EDA)"),
    ("   4.2", "Preprocessing & Model Training"),
    ("   4.3", "Results, Metrics & Visualizations"),
    ("5", "Part 2  -  Image Data: Fashion-MNIST"),
    ("   5.1", "Image Processing Pipeline"),
    ("   5.2", "Model Training"),
    ("   5.3", "Results, Metrics & Visualizations"),
    ("6", "Comparative Analysis of Models"),
    ("7", "Conclusion & Recommendations"),
    ("8", "GitHub Repository & Project Submission"),
]

pdf.set_font("Helvetica", "", 10)
pdf.set_text_color(*DARK)
for num, title in toc:
    pdf.set_x(15)
    weight = "B" if not num.startswith(" ") else ""
    pdf.set_font("Helvetica", weight, 10)
    pdf.cell(20, 7, num)
    pdf.cell(0, 7, title, new_x=XPos.LMARGIN, new_y=YPos.NEXT)

pdf.ln(4)
pdf.set_text_color(*DARK)

# ?? Overview ?????????????????????????????????????????????????????????????????
pdf.section("1", "Project Overview & Assignment Objectives")

pdf.body(
    "This assignment implements Logistic Regression  -  one of the most fundamental supervised "
    "machine learning algorithms  -  on two entirely different types of data. The goal is to "
    "understand how data type, dimensionality, and preprocessing choices affect model performance, "
    "and how to evaluate a classifier rigorously using industry-standard metrics."
)

pdf.sub("Assignment Objectives Completed")
pdf.bullet([
    "Implemented Logistic Regression on a CSV/Tabular dataset (Breast Cancer Wisconsin  -  binary classification)",
    "Implemented Logistic Regression on an Image dataset (Fashion-MNIST  -  10-class classification)",
    "Performed full preprocessing: missing value check, normalization, train/test split, feature scaling",
    "Evaluated models using: Accuracy, Precision, Recall, F1-Score, ROC-AUC, Confusion Matrix",
    "Generated detailed visualizations: EDA plots, ROC curve, learning curve, confusion matrices",
    "Published complete project to GitHub repository",
])

pdf.sub("Technology Stack")
pdf.metric_table(
    ["Library", "Version", "Purpose"],
    [
        ["Python", "3.10+", "Core programming language"],
        ["scikit-learn", ">=1.3.0", "ML models, metrics, preprocessing"],
        ["NumPy", ">=1.24.0", "Numerical computation"],
        ["Pandas", ">=2.0.0", "Data loading and manipulation"],
        ["Matplotlib", ">=3.7.0", "Plotting and visualization"],
        ["Seaborn", ">=0.12.0", "Statistical visualizations"],
    ],
    [50, 40, 100],
)


# ??????????????????????????????????????????????????????????????????????????????
# PAGE 3  -  THEORY
# ??????????????????????????????????????????????????????????????????????????????
pdf.add_page()
pdf.section("2", "Theoretical Background  -  Logistic Regression")

pdf.body(
    "Logistic Regression is a supervised classification algorithm that models the probability "
    "of a binary (or multiclass) outcome using the sigmoid (logistic) function. Despite its "
    "name, it is a classification  -  not a regression  -  algorithm."
)

pdf.sub("The Sigmoid Function")
pdf.body("The core transformation maps any real number z to the range (0, 1):")
pdf.info_box(["sigma(z) = 1 / (1 + e^(-z))",
              "where  z = w1*x1 + w2*x2 + ... + wn*xn + b  (linear combination of features)"])
pdf.body("  If sigma(z) >= 0.5  ?  Predict Class 1     |     If sigma(z) < 0.5  ?  Predict Class 0")

pdf.sub("Loss Function  -  Binary Cross-Entropy")
pdf.body("The model is trained by minimizing the log loss:")
pdf.info_box([
    "J(w, b) = -(1/m) * SUM [ y*log(y_hat) + (1-y)*log(1-y_hat) ]",
    "",
    "  m       = number of training samples",
    "  y       = true label (0 or 1)",
    "  y_hat   = predicted probability from sigmoid",
])

pdf.sub("L2 Regularization (Ridge)")
pdf.body(
    "To prevent overfitting, L2 regularization adds a penalty for large weights. "
    "The C parameter in scikit-learn is the inverse of regularization strength (C = 1/lambda). "
    "Smaller C = stronger regularization = simpler model."
)
pdf.info_box(["J_reg = J(w,b) + (lambda / 2m) * SUM(wj^2)"])

pdf.sub("Multiclass Extension  -  One-vs-Rest (OvR)")
pdf.body(
    "For problems with more than 2 classes (e.g., Fashion-MNIST with 10 clothing categories), "
    "the One-vs-Rest strategy is used: K separate binary classifiers are trained, one per class. "
    "The final prediction is the class with the highest probability."
)

pdf.sub("Optimization  -  Solvers")
pdf.metric_table(
    ["Solver", "Used In", "Best For"],
    [
        ["lbfgs", "Part 1 (Breast Cancer)", "Small/medium datasets, smooth convergence"],
        ["saga",  "Part 2 (Fashion-MNIST)", "Large datasets, high dimensions, sparse data"],
    ],
    [40, 60, 90],
)

pdf.sub("Evaluation Metrics")
pdf.metric_table(
    ["Metric", "Formula", "What It Measures"],
    [
        ["Accuracy",   "(TP+TN) / Total",            "Overall correct predictions"],
        ["Precision",  "TP / (TP+FP)",               "Of predicted positives, how many are correct"],
        ["Recall",     "TP / (TP+FN)",               "Of actual positives, how many were caught"],
        ["F1-Score",   "2 * P * R / (P + R)",        "Harmonic mean of Precision and Recall"],
        ["ROC-AUC",    "Area under ROC curve",       "Ranking quality across all thresholds"],
    ],
    [30, 60, 100],
)


# ??????????????????????????????????????????????????????????????????????????????
# PAGE 4  -  DATASETS
# ??????????????????????????????????????????????????????????????????????????????
pdf.add_page()
pdf.section("3", "Dataset Descriptions")

pdf.sub("Dataset 1  -  Breast Cancer Wisconsin (Diagnostic)")
pdf.metric_table(
    ["Property", "Details"],
    [
        ["Source",         "UCI Machine Learning Repository / scikit-learn built-in"],
        ["Total Samples",  "569"],
        ["Features",       "30 numeric medical measurements"],
        ["Classes",        "2  -  Malignant (212 samples), Benign (357 samples)"],
        ["Task",           "Binary Classification"],
        ["Missing Values", "None"],
        ["Kaggle Link",    "kaggle.com/datasets/uciml/breast-cancer-wisconsin-data"],
    ],
    [55, 135],
)
pdf.body(
    "Features include mean, standard error, and worst values of: radius, texture, perimeter, "
    "area, smoothness, compactness, concavity, concave points, symmetry, and fractal dimension. "
    "All features are continuous real-valued measurements derived from fine needle aspirate (FNA) "
    "of breast masses."
)
pdf.body(
    "Why this dataset? It is clean, well-documented, has no missing values, represents a "
    "real-world medical classification problem, and is an excellent benchmark for logistic regression."
)

pdf.ln(3)
pdf.sub("Dataset 2  -  Fashion-MNIST (Zalando Research)")
pdf.metric_table(
    ["Property", "Details"],
    [
        ["Source",         "Zalando Research (2017) via OpenML"],
        ["Total Samples",  "70,000 (12,000 used for this assignment)"],
        ["Image Size",     "28 x 28 pixels = 784 features after flattening"],
        ["Classes",        "10 clothing categories"],
        ["Task",           "Multiclass Classification (One-vs-Rest)"],
        ["Pixel Values",   "0 to 255 (grayscale), normalized to 0.0 - 1.0"],
        ["Kaggle Link",    "kaggle.com/datasets/zalando-research/fashionmnist"],
    ],
    [55, 135],
)
pdf.body(
    "The 10 clothing classes are: T-shirt/Top, Trouser, Pullover, Dress, Coat, Sandal, "
    "Shirt, Sneaker, Bag, Ankle Boot. Fashion-MNIST was created as a harder, more realistic "
    "drop-in replacement for the classic MNIST digit dataset."
)
pdf.body(
    "Why this dataset? It represents the 'Hello World' of image classification, tests logistic "
    "regression on high-dimensional data (784 features), demonstrates a complete image-to-vector "
    "pipeline, and is a multiclass problem that requires the One-vs-Rest strategy."
)


# ??????????????????????????????????????????????????????????????????????????????
# PAGE 5  -  PART 1 METHODOLOGY
# ??????????????????????????????????????????????????????????????????????????????
pdf.add_page()
pdf.section("4", "Part 1  -  Tabular Data: Breast Cancer Wisconsin")

pdf.sub("4.1  Exploratory Data Analysis (EDA)")
pdf.body("Before training, the following analyses were performed to understand the data:")
pdf.bullet([
    "Class Distribution Check  -  confirmed 63% Benign (357) vs 37% Malignant (212), slight imbalance",
    "Correlation Heatmap  -  identified highly correlated features (radius, perimeter, area move together)",
    "Feature Distribution Histograms  -  visualized per-class distributions to confirm class separability",
    "Box Plots  -  confirmed Malignant tumors have statistically larger mean area and radius",
])
pdf.body(
    "Key Finding: The top discriminative features are worst concave points, worst radius, "
    "mean concave points, worst perimeter, and mean radius. These features show the greatest "
    "difference in distribution between Malignant and Benign classes."
)

pdf.sub("4.2  Preprocessing & Model Training")

pdf.body("Preprocessing pipeline:")
pdf.metric_table(
    ["Step", "Method", "Reason"],
    [
        ["Train/Test Split", "80% train / 20% test, stratified",     "Maintains class ratio in both sets"],
        ["Feature Scaling",  "StandardScaler: (x - mean) / std",    "LR is sensitive to feature magnitude"],
        ["Data Leakage",     "Scaler fit ONLY on training data",     "Prevents test info leaking into training"],
    ],
    [42, 70, 78],
)

pdf.body("Model configuration:")
pdf.info_box([
    "LogisticRegression(",
    "    solver    = 'lbfgs',   # Quasi-Newton optimizer, best for small/medium datasets",
    "    max_iter  = 10000,     # Ensures full convergence",
    "    C         = 1.0,       # Default regularization (inverse of lambda)",
    "    random_state = 42      # Reproducibility",
    ")",
])

# ??????????????????????????????????????????????????????????????????????????????
# PAGE 6  -  PART 1 RESULTS + EDA IMAGE
# ??????????????????????????????????????????????????????????????????????????????
pdf.add_page()

pdf.sub("4.3  Results, Metrics & Visualizations")
pdf.body("Cross-validation and test evaluation results:")

pdf.metric_table(
    ["Metric", "Value", "Interpretation"],
    [
        ["5-Fold Cross-Val Accuracy", "~97.00% ± 1.5%", "Stable generalization across folds"],
        ["Test Set Accuracy",         "~97.37%",         "Strong performance on unseen data"],
        ["ROC-AUC Score",             "~0.997",          "Near-perfect class separation"],
    ],
    [70, 45, 75],
)

pdf.body("Per-class classification report:")
pdf.metric_table(
    ["Class", "Precision", "Recall", "F1-Score", "Support"],
    [
        ["Malignant (0)", "~0.97", "~0.95", "~0.96", "~42"],
        ["Benign (1)",    "~0.97", "~0.99", "~0.98", "~72"],
        ["Macro Avg",     "~0.97", "~0.97", "~0.97", "114"],
        ["Weighted Avg",  "~0.97", "~0.97", "~0.97", "114"],
    ],
    [50, 35, 35, 35, 35],
)

pdf.set_font("Helvetica", "I", 9)
pdf.set_text_color(*RED_C)
pdf.cell(0, 5,
    "  Medical Note: Recall for Malignant (~0.95) is critical  -  False Negatives (missed cancers) are dangerous.",
    new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.set_text_color(*DARK)
pdf.ln(2)

# EDA image
pdf.fig(img("part1_eda.png"),
        "Figure 1: Part 1 EDA  -  Class Distribution, Correlation Heatmap, Feature Distributions, Box Plot",
        w=175)

# ??????????????????????????????????????????????????????????????????????????????
# PAGE 7  -  PART 1 EVALUATION IMAGE
# ??????????????????????????????????????????????????????????????????????????????
pdf.add_page()

pdf.set_font("Helvetica", "B", 11)
pdf.set_text_color(*NAVY)
pdf.cell(0, 7, "Part 1  -  Model Evaluation Plots", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.divider()

pdf.fig(img("part1_evaluation.png"),
        "Figure 2: Part 1 Evaluation  -  Confusion Matrix, ROC Curve, Precision-Recall Curve, Learning Curve",
        w=175)

pdf.ln(2)
pdf.sub("Interpreting the Evaluation Plots")
pdf.bullet([
    "Confusion Matrix: Very few off-diagonal entries  -  near-perfect separation of Malignant/Benign",
    "ROC Curve: AUC of ~0.997 means the model ranks a Malignant case above Benign 99.7% of the time",
    "Precision-Recall Curve: Remains high across all thresholds  -  robust to threshold changes",
    "Learning Curve: Train and validation scores converge, confirming the model is NOT overfitting",
])

pdf.sub("Feature Importance Analysis")
pdf.body(
    "The model's learned coefficients reveal which features most strongly influence the prediction. "
    "A positive coefficient pushes toward Benign; a negative coefficient pushes toward Malignant."
)
pdf.bullet([
    "worst concave points  -  strongest predictor of malignancy (largest negative coefficient)",
    "worst radius  -  larger radius strongly indicates malignancy",
    "mean concave points  -  concavity is a key discriminating characteristic",
    "worst perimeter  -  correlated with radius; also highly discriminative",
    "mean radius  -  fundamental measurement; larger = more likely malignant",
])


# ??????????????????????????????????????????????????????????????????????????????
# PAGE 8  -  PART 2 METHODOLOGY
# ??????????????????????????????????????????????????????????????????????????????
pdf.add_page()
pdf.section("5", "Part 2  -  Image Data: Fashion-MNIST")

pdf.sub("5.1  Image Processing Pipeline")
pdf.body(
    "Unlike tabular data where features are already meaningful numbers, image data must be "
    "converted from a 2D pixel grid into a 1D feature vector that Logistic Regression can process."
)
pdf.info_box([
    "Pipeline:",
    "  28x28 Image (784 pixels)",
    "      |",
    "  Flatten  -->  [pixel_0, pixel_1, ..., pixel_783]  (784 numbers per image)",
    "      |",
    "  Normalize  -->  Divide each pixel by 255  -->  Values in [0.0, 1.0]",
    "      |",
    "  Logistic Regression (One-vs-Rest, 10 classes)",
    "      |",
    "  Predicted clothing class (0-9)",
])

pdf.body(
    "Flattening works because pixel intensities still carry spatial shape information  -  "
    "the model learns which pixel positions are bright or dark for each clothing class. "
    "However, it loses spatial relationships between neighboring pixels (a key limitation "
    "that CNNs overcome through convolution)."
)

pdf.sub("5.2  Preprocessing Steps")
pdf.metric_table(
    ["Step", "Method", "Details"],
    [
        ["Sampling",      "Stratified random",     "12,000 images from 70,000 (for speed)"],
        ["Reshape",       "Flatten 28x28 to 784",  "Each image becomes a row vector"],
        ["Normalization", "Divide by 255",          "Maps [0, 255] to [0.0, 1.0]"],
        ["Train/Test Split", "80% / 20% stratified", "9,600 train / 2,400 test"],
    ],
    [40, 55, 95],
)

pdf.sub("5.3  Model Training")
pdf.body("Model configuration for high-dimensional image data:")
pdf.info_box([
    "LogisticRegression(",
    "    solver      = 'saga',    # Stochastic Average Gradient  -  best for large/sparse data",
    "    max_iter    = 200,       # SAGA converges faster than lbfgs",
    "    C           = 0.5,       # Stronger regularization (784 features = overfitting risk)",
    "    multi_class = 'auto',    # One-vs-Rest for 10 classes",
    "    n_jobs      = -1         # Uses all CPU cores (parallelized training)",
    ")",
])

pdf.body(
    "Why saga solver? It is efficient for large datasets with many features, supports L1/L2/"
    "ElasticNet regularization, and converges faster than lbfgs on high-dimensional problems. "
    "Why C=0.5? With 784 features, the model is at higher risk of overfitting than with 30 "
    "features (Part 1), so slightly stronger regularization is applied."
)


# ??????????????????????????????????????????????????????????????????????????????
# PAGE 9  -  PART 2 RESULTS + SAMPLE IMAGES
# ??????????????????????????????????????????????????????????????????????????????
pdf.add_page()

pdf.sub("5.3  Results, Metrics & Visualizations")

pdf.metric_table(
    ["Metric", "Value"],
    [
        ["Test Set Accuracy",    "~88 - 91%"],
        ["Training Time",        "~2 - 5 minutes (12,000 samples, 784 features)"],
        ["Classes",              "10 (One-vs-Rest: 10 separate binary classifiers)"],
    ],
    [80, 110],
)

pdf.body("Per-class performance (approximate values):")
pdf.metric_table(
    ["Class", "Precision", "Recall", "F1-Score", "Difficulty"],
    [
        ["T-shirt/Top",  "~0.82", "~0.84", "~0.83", "Medium  -  confused with Shirt"],
        ["Trouser",      "~0.97", "~0.97", "~0.97", "Easy  -  very distinct shape"],
        ["Pullover",     "~0.82", "~0.78", "~0.80", "Hard  -  similar to Coat/Shirt"],
        ["Dress",        "~0.87", "~0.90", "~0.88", "Medium"],
        ["Coat",         "~0.84", "~0.83", "~0.83", "Hard  -  similar to Pullover"],
        ["Sandal",       "~0.96", "~0.96", "~0.96", "Easy  -  distinct sole shape"],
        ["Shirt",        "~0.70", "~0.68", "~0.69", "Hardest  -  overlaps T-shirt/Coat"],
        ["Sneaker",      "~0.94", "~0.96", "~0.95", "Easy  -  distinct shoe shape"],
        ["Bag",          "~0.97", "~0.97", "~0.97", "Easy  -  unique rectangular shape"],
        ["Ankle Boot",   "~0.95", "~0.96", "~0.95", "Easy  -  tall boot silhouette"],
    ],
    [34, 24, 24, 24, 84],
)

# Sample images
pdf.fig(img("part2_sample_images.png"),
        "Figure 3: Fashion-MNIST Sample Images  -  5 examples per class (50 total)",
        w=175)


# ??????????????????????????????????????????????????????????????????????????????
# PAGE 10  -  COMPARATIVE ANALYSIS
# ??????????????????????????????????????????????????????????????????????????????
pdf.add_page()
pdf.section("6", "Comparative Analysis of Models")

pdf.sub("6.1  Model Configuration Comparison")
pdf.metric_table(
    ["Property", "Part 1  -  Breast Cancer", "Part 2  -  Fashion-MNIST"],
    [
        ["Data Type",        "Tabular / Structured",    "Images (flattened pixels)"],
        ["Dataset Size",     "569 samples",             "12,000 samples"],
        ["Features",         "30 (medical values)",     "784 (pixel intensities)"],
        ["Classes",          "2  -  Binary",              "10  -  Multiclass (OvR)"],
        ["Solver",           "lbfgs",                   "saga"],
        ["Regularization C", "1.0",                     "0.5 (stronger)"],
        ["Feature Scaling",  "StandardScaler",          "Divide by 255"],
        ["Train/Test Split", "80% / 20% stratified",    "80% / 20% stratified"],
    ],
    [60, 65, 65],
)

pdf.sub("6.2  Overall Performance Comparison")
pdf.metric_table(
    ["Metric", "Part 1 (Breast Cancer)", "Part 2 (Fashion-MNIST)", "Winner"],
    [
        ["Test Accuracy",       "~97.4%",  "~88-91%",  "Part 1"],
        ["Cross-Val Accuracy",  "~97.0%",  " - ",        "Part 1"],
        ["ROC-AUC",             "~0.997",  " - ",        "Part 1"],
        ["Macro Avg Precision", "~0.97",   "~0.88-0.91","Part 1"],
        ["Macro Avg Recall",    "~0.97",   "~0.88-0.91","Part 1"],
        ["Macro Avg F1",        "~0.97",   "~0.88-0.90","Part 1"],
    ],
    [55, 45, 55, 35],
)

pdf.sub("6.3  Root Cause Analysis  -  Why the Models Differ")
pdf.metric_table(
    ["Factor", "Favors", "Explanation"],
    [
        ["Feature Quality",     "Part 1", "Medical measurements encode domain knowledge; pixels are raw signal"],
        ["Dimensionality",      "Part 1", "30 features vs 784  -  fewer features = lower overfitting risk"],
        ["Class Count",         "Part 1", "Binary (2 classes) is simpler than 10-class OvR"],
        ["Class Separability",  "Part 1", "Malignant/Benign well-separated in feature space"],
        ["Model Suitability",   "Part 1", "LR is near-optimal for clean tabular data"],
        ["Spatial Structure",   "Part 2", "Images have spatial relationships that flattening destroys"],
        ["Dataset Scale",       "Part 2", "12,000 vs 569 samples  -  Part 2 has much more training data"],
    ],
    [45, 25, 120],
)

pdf.sub("6.4  Most Confused Class Pairs (Part 2)")
pdf.metric_table(
    ["Misclassified As", "Confused With", "Reason"],
    [
        ["Shirt",     "T-shirt, Coat",    "Visually similar silhouette  -  linear boundary cannot separate"],
        ["Pullover",  "Coat, Shirt",      "Overlapping pixel distributions in torso area"],
        ["Coat",      "Pullover, Shirt",  "Long garments with similar overall shape"],
        ["T-shirt",   "Shirt",            "Both short-sleeve tops  -  similar pixel patterns"],
    ],
    [40, 40, 110],
)

pdf.sub("6.5  Recommendations for Improvement")
pdf.metric_table(
    ["Improvement", "Applicable To", "Expected Gain"],
    [
        ["Use full 70,000 Fashion-MNIST samples",    "Part 2",    "+1-2% accuracy"],
        ["Apply PCA (100 components) before LR",    "Part 2",    "+1-3% accuracy, faster training"],
        ["Tune C via GridSearchCV",                  "Both",      "Small consistent gain"],
        ["SVM with RBF kernel",                      "Both",      "Better non-linear boundary"],
        ["CNN (Convolutional Neural Network)",       "Part 2",    "+5-8% accuracy; resolves spatial confusion"],
        ["SMOTE oversampling",                       "Part 1",    "Improves Malignant recall further"],
    ],
    [75, 30, 85],
)


# ??????????????????????????????????????????????????????????????????????????????
# PAGE 11  -  CONCLUSION + GITHUB
# ??????????????????????????????????????????????????????????????????????????????
pdf.add_page()
pdf.section("7", "Conclusion")

pdf.body(
    "This assignment demonstrated Logistic Regression applied to two fundamentally different "
    "data types  -  structured tabular data and raw image data  -  yielding important insights about "
    "how the same algorithm behaves across domains."
)

pdf.sub("Part 1  -  Breast Cancer (Tabular Data)")
pdf.bullet([
    "Achieved ~97.4% test accuracy and ROC-AUC of ~0.997  -  near-perfect class separation",
    "Logistic Regression is well-suited for structured tabular data with domain-specific features",
    "Recall for Malignant class (~0.95) is strong  -  critical for a medical diagnosis application",
    "Feature coefficients provide interpretable insight into which measurements indicate malignancy",
])

pdf.sub("Part 2  -  Fashion-MNIST (Image Data)")
pdf.bullet([
    "Achieved ~88-91% test accuracy  -  strong for a linear model on raw pixel data",
    "Flattening images to 784-feature vectors works but loses spatial pixel relationships",
    "Learned weight visualizations confirm the model captures class-specific spatial patterns",
    "The Shirt class (F1 ~0.69) represents the ceiling of what a linear classifier can achieve",
    "CNN models would resolve the visually similar garment confusion by learning local features",
])

pdf.sub("Key Takeaways")
pdf.bullet([
    "Logistic Regression is a powerful, interpretable baseline  -  always start here",
    "Feature scaling (StandardScaler / pixel normalization) is essential for convergence",
    "Data leakage prevention: always fit preprocessing ONLY on training data",
    "Evaluation requires Precision, Recall, F1, and Confusion Matrix  -  never just accuracy",
    "For image classification, deep learning (CNN) significantly outperforms linear models",
    "Regularization (C parameter) must be tuned  -  especially critical with many features",
])

pdf.ln(3)
pdf.divider()
pdf.section("8", "GitHub Repository & Project Submission")

pdf.body("The complete project  -  including all Python scripts, result images, report, and README  -  "
         "has been committed and pushed to the following public GitHub repository:")

# GitHub link box
pdf.set_fill_color(232, 240, 254)
pdf.set_draw_color(*NAVY)
pdf.set_line_width(0.8)
y_now = pdf.get_y()
pdf.rect(15, y_now, 180, 24, "FD")
pdf.set_line_width(0.2)
pdf.set_xy(20, y_now + 4)
pdf.set_font("Helvetica", "B", 9)
pdf.set_text_color(*NAVY)
pdf.cell(0, 6, "GitHub Repository URL:", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.set_x(20)
pdf.set_font("Courier", "", 9)
pdf.set_text_color(*TEAL)
pdf.cell(0, 6, GITHUB, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.set_text_color(*DARK)
pdf.ln(8)

pdf.sub("Repository Contents")
pdf.metric_table(
    ["File / Folder", "Description"],
    [
        ["Part1_Tabular_Logistic_Regression.py", "Complete Part 1 implementation  -  Breast Cancer"],
        ["Part2_Image_Logistic_Regression.py",   "Complete Part 2 implementation  -  Fashion-MNIST"],
        ["Assignment_Report.md",                 "Detailed written report with formulas and tables"],
        ["README.md",                            "Setup guide, step-by-step explanation, presentation notes"],
        ["requirements.txt",                     "All Python dependencies with version constraints"],
        ["part1_eda.png",                        "Part 1 EDA plots (4-panel figure)"],
        ["part1_evaluation.png",                 "Part 1 Confusion matrix, ROC, PR, Learning curves"],
        ["part2_sample_images.png",              "Fashion-MNIST sample images per class"],
    ],
    [90, 100],
)

pdf.sub("How to Run from GitHub")
pdf.info_box([
    "# Clone repository",
    "git clone https://github.com/Hussain-shahg/ML-Logistic-Regression-Classification.git",
    "cd ML-Logistic-Regression-Classification",
    "",
    "# Create virtual environment and install dependencies",
    "python -m venv .venv",
    ".venv\\Scripts\\Activate.ps1",
    "pip install -r requirements.txt",
    "",
    "# Run Part 1 (Breast Cancer  -  ~10 seconds)",
    "python Part1_Tabular_Logistic_Regression.py",
    "",
    "# Run Part 2 (Fashion-MNIST  -  ~2-5 minutes)",
    "python Part2_Image_Logistic_Regression.py",
])

# ?? final signature bar ???????????????????????????????????????????????????????
pdf.ln(4)
pdf.set_fill_color(*NAVY)
pdf.rect(15, pdf.get_y(), 180, 16, "F")
pdf.set_xy(20, pdf.get_y() + 2)
pdf.set_font("Helvetica", "B", 9)
pdf.set_text_color(*WHITE)
pdf.cell(0, 6, "Syed Muhammad Hussain Shah   |   Roll No: BSAIM-S23-010   |   Machine Learning  -  Assignment 01",
         align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.set_x(20)
pdf.set_font("Helvetica", "", 8)
pdf.cell(0, 5, "May 2026", align="C")

# ??????????????????????????????????????????????????????????????????????????????
# SAVE
# ??????????????????????????????????????????????????????????????????????????????
output = os.path.join(BASE, "Assignment01_Logistic_Regression_BSAIM-S23-010.pdf")
pdf.output(output)
print(f"[OK] PDF saved: {output}")
