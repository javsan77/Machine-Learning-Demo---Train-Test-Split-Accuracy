# Machine Learning Demo - Train/Test Split & Accuracy

A simple demonstration of machine learning fundamentals using scikit-learn. This project shows how to split data, make predictions, and evaluate model accuracy.

## 📋 Description

This is an educational example that demonstrates:
- Creating sample datasets
- Splitting data into training and test sets
- Making predictions
- Calculating model accuracy

Perfect for beginners learning the basics of machine learning workflows!

## 🚀 Features

- **Data Generation**: Creates simple synthetic data with features and labels
- **Train/Test Split**: Demonstrates the 80/20 split methodology
- **Prediction Simulation**: Shows how predictions are structured
- **Accuracy Calculation**: Evaluates model performance using accuracy metrics

## 📦 Requirements

```bash
numpy
scikit-learn
```

## 🔧 Installation

1. Clone this repository:
```bash
git clone https://github.com/javsan77/Machine-Learning-Demo---Train-Test-Split-Accuracy.git
cd ml-demo
```

2. Install dependencies:
```bash
pip install numpy scikit-learn
```

## 💻 Usage

Run the script:
```bash
python3 main.py
```

Expected output:
```
Model accuracy on the test set: 0.5000
```

## 📊 How It Works

1. **Data Creation**: Generates 10 samples with values from 1 to 10
   - Features (X): `[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]`
   - Labels (y): `[0, 0, 0, 0, 1, 1, 1, 1, 1, 1]`

2. **Data Splitting**: Divides data into:
   - Training set: 80% of data
   - Test set: 20% of data

3. **Predictions**: Simulates a model that always predicts class `1`

4. **Evaluation**: Compares predictions against true labels to calculate accuracy

## 🎓 Learning Objectives

This project helps you understand:
- The importance of train/test splits
- How to structure machine learning workflows
- Basic evaluation metrics
- Working with numpy arrays and scikit-learn

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

Javier Sanchez Ayte - https://www.linkedin.com/in/javier-sanchez-ayte/

## 🙏 Acknowledgments

- Built with [scikit-learn](https://scikit-learn.org/)
- Inspired by machine learning fundamentals

---

⭐ If you found this helpful, please give it a star!