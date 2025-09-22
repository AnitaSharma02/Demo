import random

news_list = [
    "Scientists discover a new species of bird in the Amazon rainforest.",
    "A major breakthrough in renewable energy technology has been announced.",
    "The stock market reaches an all-time high amid economic optimism.",
    "A new art exhibition opens in downtown New York, featuring contemporary artists.",
    "Researchers develop a promising new treatment for Alzheimer's disease.",
    "A historic peace agreement has been signed between two long-standing rival nations.",
    "The latest smartphone model has been released, boasting cutting-edge features.",
    "A popular travel destination has reopened to tourists after a long closure.",
    "A significant archaeological find sheds light on ancient civilizations.",
    "A new study reveals the benefits of a plant-based diet for overall health."
]

actions = [ "at red Fort", "in India", "in USA", "in UK", "in Australia", "in Canada", "in Germany", "in France", "in Japan", "in China"]   

things = ["a new species of bird", "a major breakthrough in renewable energy technology", "the stock market", "a new art exhibition", "a promising new treatment for Alzheimer's disease", "a historic peace agreement", "the latest smartphone model", "a popular travel destination", "a significant archaeological find", "the benefits of a plant-based diet"]  

# start headline loop

while True:
    subject = random.choice(news_list)
    action = random.choice(actions)
    thing = random.choice(things)

    headline = f"Breaking News {subject} {action} related to {thing}."
    print(headline)

    user_input = input("Press Enter to generate another headline or type 'exit' to quit: ").strip().lower() # to remove extra spaces
    if user_input == 'exit':
        break

# end headline loop