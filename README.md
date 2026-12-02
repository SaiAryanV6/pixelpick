# pixelpick

PixelPick is a Python app that helps gaming stores decide which games to recommend to customers based on their budget, player ratings, and average playtime. By analyzing Steam game data, the app identifies affordable, highly rated games that provide good value for their price, helping customers make better purchasing decisions.

**Budget Input:** PixelPick uses a budget of 20 dollars as an example in the Google Colab notebook. Users can customize their budget between 0 and 100 dollars using the slider on the Streamlit website. The Budget and Best Overall tabs update automatically based on the selected budget, while the other three tabs analyze the full dataset.


## Live PixelPick Web App (STREAMLIT VERSION OF PIXELPICK)

I also created an interactive Streamlit version of PixelPick.
Users can choose their budget, view game recommendations,
and compare game prices, player ratings, playtime, and discounts
through five different analysis tabs.

[Try PixelPick Here](https://pixelpick-saivallepu.streamlit.app/)


> A course project for **MIST 4600: Computer Programming in Business** at the University of Georgia's Terry College of Business.

## Problem
Gaming stores want to identify games for their customer base based on price as well as a good return on investment. Although it is easy to compare pricing and/or player rating and/or average playtime for every single one of these hundred's of games, it will take up valuable time. PixelPick identifies games which are likely candidates for recommendation using Steam data.


## What it does
PixelPick uses pandas to analyze a dataset of 1,000 Steam games and answer five questions:

1. Budget: Which highly rated games fit within a customer's budget?
2. Value: Which games offer the most hours of gameplay for their price?
3. Best overall: Which games have the best combination of affordable prices, high player ratings, and long average playtime?
4. Free vs. Paid: How do free games compare to paid games in terms of player ratings and average playtime?
5. Discounts: Which games have the biggest discounts, and are they still worth buying based on their ratings?
   
The app uses Python functions and pandas to analyze game prices, ratings, playtime, and discounts. It also includes a class called PixelPickApp that recommends games based on a customer's budget.

Matplotlib is used to create charts comparing the prices, ratings, and average playtime of recommended games.
   
## Data
The [Steam Games Dataset](https://www.kaggle.com/datasets/artermiloff/steam-games-dataset) on Kaggle, collected in March 2025. The project uses a sample of 1,000 games.

## Built with
- Python for the main program and functions
- pandas for filtering, sorting, and analyzing game data
- Outside Tool Matplotlib for visualizing game prices, positive reviews, and average playtime
- Google Colab for writing and running the notebook
- GitHub for storing and sharing the project

## How to run it
Open the pixelpick.ipynb notebook in Google Colab using the Open in Colab option on GitHub.

Click Runtime → Run all.

The notebook automatically loads steam_games.csv from this public GitHub repository.

The program uses pandas to answer the three questions and display the results.

The PixelPickApp class generates recommendations using a $20 example budget.

Matplotlib displays charts comparing the recommended games' prices, ratings, and average playtime.

## Example output
When a customer has a $20 budget, PixelPick recommends these games:

| Game | Price | Positive Reviews | Average Playtime |
|---|---|---|---|
| HoloCure - Save the Fans! | $0.00 | 99% | 0.0 hours |
| Stardew Valley | $14.99 | 98% | 81.2 hours |
| People Playground | $9.99 | 98% | 51.1 hours |
| Vampire Survivors | $4.99 | 98% | 38.2 hours |
| Pizza Tower | $19.99 | 98% | 19.0 hours |

Stardew Valley is one of the recommended games because it costs $14.99, has a 98% positive review rating, and has an average playtime of 81.2 hours.

PixelPick also compares gameplay hours per dollar. For example, Killing Floor 2 offers approximately 182.7 hours of average gameplay per dollar based on the dataset.

These results are based on the Steam games dataset, not live Steam prices.

## AI Use Disclosure
AI Use Disclosure
I used AI tools while completing this project: Yes
Tools used: ChatGPT
What I asked AI for: I used ChatGPT to help with Python functions, organizing the project, understanding and fixing errors, creating the class, and helping organize Matplotlib to visualize the results.

What I added, changed, or fixed: I organized the and edit code in Google Colab, tested the functions with my Steam dataset, checked the outputs, and made changes to the project description.

What I designed and wrote myself: I came up with the PixelPick idea and its five business questions. I also worked on writing and organizing the Python code, creating functions to analyze game prices, ratings, and playtime, testing the results, and making changes to improve the recommendations.

I understand every line of code I am submitting: Yes

## Author
Sai Vallepu
