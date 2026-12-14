#greedy approach
def knapsack01(weight,prices,W):
    n=len(weight)
    items=[]
    for i in range(n):
        ratio=prices[i]/weight[i]
        items.append((ratio,weight[i],prices[i],i))
    items.sort(key=lambda x:x[0],reverse=True)
    total_profit=0
    selected_items=[]
    for ratio,wt,pr,idx in items:
        if(wt<W):
            selected_items.append(idx)
            total_profit+=pr
            W=W-wt
        #for global (fraction knapsac)
        else:
            frac=W/wt
            total_profit=total_profit+(pr*frac)
            selected_items.append((idx,frac))
            W=0
            break

    print("total_profit is :", total_profit)
    print("selected items are:",selected_items)



weight=[24,26,78,44,67,55]
prices=[12,66,45,170,55,34]
W=100 #max carrying capacity of the bag
knapsack01(weight,prices,W)