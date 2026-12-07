
import nltk
import re

# Download required NLTK resources
nltk.download('wordnet')
nltk.download('omw-1.4')
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')

from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize

# Initialize once
stop_words = set(stopwords.words('english'))
lemmatizer = WordNetLemmatizer()


def preprocess(review):

    # Convert review to lowercase
    review_lower = review.lower()

    # Remove punctuation and numbers
    review_puncs_nums_removed = re.sub(r"[^a-z\s]", "", review_lower)

    # Tokenize review
    review_tokens = word_tokenize(review_puncs_nums_removed)

    # Preserve important negative words
    negation_words = {"not", "no", "nor", "never"}

    # Remove stopwords
    review_tokens_stopwords_removed = [
        token for token in review_tokens
        if token not in stop_words or token in negation_words
    ]

    # Lemmatization
    lemmatized_tokens = [
        lemmatizer.lemmatize(token, pos='n')
        for token in review_tokens_stopwords_removed
    ]

    # Return cleaned review
    return " ".join(lemmatized_tokens)


if __name__ == "__main__":
    review = "The product was not good and broken!!!"
    print(preprocess(review))
