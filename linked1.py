class Node:
    def __init__(self, d):
        self.data = d
        self.Next = None


class clinked_list:
    def __init__(self):
        self.head = None

    def insert_first(self, x): # insert be first
        if self.head is None:
            self.head = Node(x) # sakht node jadid va dadan head be aan
            self.head.Next = self.head # choon 1 greh ast be khodesh eshare mikonad va halghe tashkil mishavad
            return

        a = Node(x) # agar list khali nabood, node jadid a sakhte mishavad
        a.Next = self.head # node jadid be node feli vasl mishavad
        c = self.head # baraye peimayesh list

        # print(11111111111111111111111111111111)
        while c.Next != self.head:
            # print(C.data)
            # print(self.Head.data)
            # print(C.Next.data)
            # print(222222222222222222)
            c = c.Next # raftan be node baedi
        # print(C.data)
        # print(self.Head.data)
        # print(C.Next.data)
        # print(222222222222222222)

        c.Next = a # node akhar ra be node jadid vasl mikonad
        self.head = a # node jadid be onvan Head jadid taein mishavad

    def insert_last(self, x):
        if self.head is None: # agar khali bood
            self.insert_first(x) # az haman method insert_first estefade kon
            return

        A = Node(x) # sakht node jadid A
        C = self.head # peimayesh

        while C.Next != self.head:
            C = C.Next # ta residan be node akhar edame bede

        C.Next = A # node akhar be node jadid vasl mishavad
        A.Next = self.head # node jadid be Head vasl mishavad va halghe kamel mishavad

    def insert_after(self, x, y): # x ra baed az nodi ba meghdar y darj konad
        if self.head is None: # agar list khali bood
            print("list is empty")
            return

        C = self.head # baraye search

        while C.data != y: # ta zamani ke meghdar node barabar y nashode jlo bro
            if C.Next == self.head: # vaghti be node akhar residim va y peyda nashod
                print("y not found")
                return

            C = C.Next # raftan be node baedi

        if C.Next == self.head: # agar y akharin node bashad
            self.insert_last(x) # chon baed az aan entehaye list ast, az insert_last estefade kon
            return

        A = Node(x) # agar y yaft shood va akharin node nabod, node jadid A ra besaz
        A.Next = C.Next # node jadid be node baed az y vasl mishavad
        C.Next = A # y be node jadid vasl mishavad

    def Del_first(self):
        if self.head is None:
            print("list is empty")
            return

        if self.head.Next == self.head: # agar tak nodi bood
            del self.head # hazf node Head
            self.head = None # list khali mishavad
            return

        C = self.head # baraye peimayesh

        while C.Next != self.head: # ta residan be node akhar bro jlo
            C = C.Next

        C.Next = C.Next.Next # chon node c haman Head ast va c.next node dovom, pas c.next.next be node dovom vaasl mishavad

        del self.head # del node aval
        self.head = C.Next # node dovom, head jadid misahvad

    def Del_last(self):
        if self.head is None:
            print("list is empty")
            return

        if self.head.Next == self.head: # tak nodi
            del self.head # hamono del koon
            self.head = None
            return

        C = self.head # peymayesh

        while C.Next.Next != self.head:# ta residan be node yeki monde ba last jelo miravad
            C = C.Next

        C1 = C.Next # c1 node last ast
        C.Next = C1.Next # node yeki monde be akhar be head vasl mishavad
        del C1 # hazh node last

    def Del_after(self, x):
        if self.head is None:
            print("list is empty")
            return

        if self.head.Next == self.head: # tak nodi
            print("single Node")
            return

        C = self.head # peymayesh

        while C.data != x: # ta peyda shodan Node x jlo bro
            if C.Next == self.head: # agar be node last residim va node x yaft nashod
                print("node x not found")
                return

            C = C.Next # raftan be node baedi
        C1 = C.Next # node baed az x
        C.Next = C.Next.Next # x be node baed az nodee baedi vasl mishavad
        del C1 # hazf node baedi

    # def show(self):
    #     if self.head == None:
    #         print("لیست خالی است.")
    #         return

    #     C = self.head

    #     while C.Next != self.head:
    #         print(C.data)
    #         C = C.Next
    #     print(C.data)

    





L = clinked_list()

for x in [10, 20, 30]:
    L.insert_last(x)

L.insert_first(5)

L.insert_after(25, 20)

# L.Del_first()

# L.Del_last()

# L.Del_after(10)

L.insert_first(7)

L.show()
