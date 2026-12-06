class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        # create a UF with account idx
        # create a lookup of email -> first account idx
        # also create an lookup of email -> name
        
        # iterate through accounts 
        # and if an email appears twice, union the two accounts

        # Go through the email -> idx and find the parent of that idx. Use that to access a dictionary entry that stores a persons name and list of emails
        # all emails in accounts with the same parent gets added to the list, and then sort



        parent = [i for i in range(len(accounts))]
        size = [1] * len(accounts)

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]

            return x

        def union(x, y):
            u, v = find(x), find(y)

            if u == v:
                return

            if size[v] > size[u]:
                parent[u] = v
                size[v] += size[u]

            else:
                parent[v] = u
                size[u] += size[v]


        email_to_idx = dict()
        accountToEmails = dict()
        for i in range(len(accounts)):
            for j in range(1, len(accounts[i])):
                if accounts[i][j] not in email_to_idx:
                    email_to_idx[accounts[i][j]] = i

                else:
                    union(email_to_idx[accounts[i][j]], i)


        
        for i in range(len(accounts)):
            owner = find(i)

            if owner not in accountToEmails:
                accountToEmails[owner] = set()

            for j in range(1, len(accounts[i])):
                accountToEmails[owner].add(accounts[i][j])

        res = []
        for owner in accountToEmails.keys():
            res.append([accounts[owner][0]] + sorted(accountToEmails[owner]))

        return res

                