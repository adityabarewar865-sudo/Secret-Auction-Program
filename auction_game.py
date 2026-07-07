import random
from auction_art import gavel
print(gavel)
def find_highest_bidder(bidding_dictionary):
    winner = ""
    highest_bid = 0
    max(bidding_dictionary)
    for bidder in bidding_dictionary:
        bid_amount = bidding_dictionary[bidder]
        if bid_amount > highest_bid:
            highest_bid = bid_amount
            winner = bidder
    print(f"The winner is {winner}: with a Highest bid of ${highest_bid}.")
bids = {}
continue_bidding = True
while continue_bidding:
    name = input("Please tell us your name: \n")
    price = int(input("How much price do you want to bid? \n"))
    bids[name]= price
    should_conitnue = input("Are there any other bidders? Type 'yes' or 'no'.\n").lower()
    if should_conitnue == "no":

     continue_bidding = False
     find_highest_bidder(bids)
    elif should_conitnue == "yes":
        print("\n" * 20)
     

