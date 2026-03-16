#!/usr/bin/env python3
"""Event sourcing — append-only event log with projection."""
import json,copy
class EventStore:
    def __init__(self):self.events=[];self.version=0
    def append(self,event):
        self.version+=1;self.events.append({"version":self.version,"data":event})
    def get_events(self,from_version=0):
        return [e for e in self.events if e["version"]>from_version]
class BankAccount:
    def __init__(self):self.balance=0;self.store=EventStore()
    def deposit(self,amount):
        self.store.append({"type":"deposit","amount":amount});self.balance+=amount
    def withdraw(self,amount):
        if amount>self.balance: raise ValueError("Insufficient funds")
        self.store.append({"type":"withdraw","amount":amount});self.balance-=amount
    def replay(self):
        self.balance=0
        for e in self.store.events:
            if e["data"]["type"]=="deposit": self.balance+=e["data"]["amount"]
            elif e["data"]["type"]=="withdraw": self.balance-=e["data"]["amount"]
        return self.balance
def main():
    acc=BankAccount();acc.deposit(100);acc.deposit(50);acc.withdraw(30)
    print(f"Balance: {acc.balance}, Events: {len(acc.store.events)}")
    print(f"Replayed: {acc.replay()}")
if __name__=="__main__":main()
