# AI & Machine Learning — Quick Reference Notes

## Core Concepts

### What is Machine Learning?
Machine learning is a subset of artificial intelligence where systems learn from data
to make predictions or decisions without being explicitly programmed for each task.

Types of ML:
- Supervised Learning: labeled input-output pairs (classification, regression)
- Unsupervised Learning: find patterns in unlabeled data (clustering, dimensionality reduction)
- Reinforcement Learning: agent learns by interacting with environment and receiving rewards

---

## Key Algorithms

### Linear Regression
Used to predict continuous values.
y = mx + b
Cost function: Mean Squared Error (MSE)
Optimized using: Gradient Descent

### Logistic Regression
Used for binary classification.
Output: probability between 0 and 1 using sigmoid function
sigmoid(x) = 1 / (1 + e^(-x))

### Decision Trees
- Split data based on feature thresholds
- Prone to overfitting — use Random Forest or XGBoost instead
- Easy to interpret and visualize

### Random Forest
- Ensemble of decision trees
- Uses bagging (bootstrap aggregating)
- Reduces overfitting compared to single tree
- Good default choice for structured/tabular data

### K-Means Clustering
- Unsupervised — groups data into K clusters
- Iteratively assigns points to nearest centroid
- Choose K using elbow method

---

## Neural Networks & Deep Learning

### Perceptron
Single neuron: weighted sum of inputs → activation function → output

### Activation Functions
- ReLU: max(0, x) — most common in hidden layers
- Sigmoid: 0 to 1 — used in output for binary classification
- Softmax: multi-class output probabilities
- Tanh: -1 to 1

### Backpropagation
- Computes gradients of loss w.r.t. each weight
- Chain rule applied layer by layer
- Weights updated using gradient descent

### Overfitting Solutions
- Dropout: randomly disable neurons during training
- L1/L2 Regularization: penalize large weights
- Early stopping: stop when validation loss increases
- Data augmentation: artificially expand training set

---

## Large Language Models (LLMs)

### How LLMs Work
LLMs are transformer-based neural networks trained on massive text corpora.
They predict the next token given a sequence of previous tokens.

Key components:
- Tokenization: text split into subword units
- Embeddings: tokens mapped to dense vector representations
- Attention mechanism: model learns which tokens to focus on
- Transformer layers: stacked self-attention + feed-forward blocks

### Attention Mechanism (TF-IDF analogy)
Similar to TF-IDF in search — attention weights determine how much focus
each word gets relative to others in context. High-weight connections = relevant.

Attention(Q, K, V) = softmax(QK^T / sqrt(d_k)) * V

### Popular LLMs (2024)
- GPT-4 (OpenAI)
- Claude 3 (Anthropic) — known for safety and long context
- Gemini (Google DeepMind)
- Llama 3 (Meta) — open source
- Mistral — lightweight, open source

### Prompt Engineering Tips
- Be specific and detailed in instructions
- Use examples (few-shot prompting)
- Chain-of-thought: ask model to think step by step
- System prompts: set context and persona
- Temperature: 0 = deterministic, 1 = creative

### RAG (Retrieval Augmented Generation)
Combines search with LLM generation:
1. User asks question
2. System searches knowledge base (vector DB or inverted index)
3. Relevant chunks passed to LLM as context
4. LLM generates answer grounded in retrieved documents

Use cases: chatbots over documents, internal knowledge bases, customer support

---

## Vector Databases

Used to store and search embeddings (dense vectors).

Popular options:
- Pinecone (managed, cloud)
- Weaviate (open source)
- Chroma (lightweight, local)
- pgvector (PostgreSQL extension)

Similarity search: cosine similarity, dot product, euclidean distance

---

## Model Evaluation Metrics

### Classification
- Accuracy: correct / total
- Precision: TP / (TP + FP)
- Recall: TP / (TP + FN)
- F1 Score: harmonic mean of precision and recall
- ROC-AUC: area under ROC curve

### Regression
- MAE: Mean Absolute Error
- MSE: Mean Squared Error
- RMSE: Root Mean Squared Error
- R²: coefficient of determination

---

## AI Tools & Frameworks

| Tool          | Purpose                              |
|---------------|--------------------------------------|
| scikit-learn  | Classical ML algorithms              |
| TensorFlow    | Deep learning (Google)               |
| PyTorch       | Deep learning (Meta) — research fav  |
| HuggingFace   | Pre-trained models & datasets        |
| LangChain     | LLM application framework            |
| OpenAI API    | GPT models via API                   |
| Anthropic API | Claude models via API                |
| Ollama        | Run LLMs locally                     |

---

## Interview Questions — AI/ML

Q: What is the bias-variance tradeoff?
A: High bias = underfitting (model too simple). High variance = overfitting (model too complex).
   Goal is to find the sweet spot with good generalization.

Q: What is gradient descent?
A: Optimization algorithm that iteratively adjusts parameters in the direction
   that minimizes the loss function. Learning rate controls step size.

Q: Difference between bagging and boosting?
A: Bagging: parallel, reduces variance (Random Forest)
   Boosting: sequential, reduces bias (XGBoost, AdaBoost)

Q: What is regularization?
A: Technique to prevent overfitting by adding a penalty term to the loss function.
   L1 (Lasso) can zero out features. L2 (Ridge) shrinks weights smoothly.
