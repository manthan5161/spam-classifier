import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Step 1: Create simple data
data = {
    'text': [
        'Win money now',
        'Hello friend',
        'Free prize',
        'How are you',
        'Claim your reward',
        'Let’s meet tomorrow',
        'Earn cash fast',
        'Good morning'
    ],
    'label': [1, 0, 1, 0, 1, 0, 1, 0]  # 1 = Spam, 0 = Not Spam
}

df = pd.DataFrame(data)

# Step 2: Convert text into numbers
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(df['text'])
y = df['label']

# Step 3: Train model
model = MultinomialNB()
model.fit(X, y)

# Step 4: Test it
test_message = ["Win a free iPhone now"]
test_vec = vectorizer.transform(test_message)

prediction = model.predict(test_vec)

# Step 5: Output result
if prediction[0] == 1:
    print("Spam 🚨")
else:
    print("Not Spam ✅")