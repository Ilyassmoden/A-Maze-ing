class BrowserHistory:

    def __init__(self, homepage: str):
        self.homepage_list = []
        self.homepage_list.append(homepage)
        self.index = 0
        self.size = 1
       

    def visit(self, url: str) -> None:
        if(self.index != self.size - 1):
            del self.homepage_list[self.index + 1:]
            self.size = self.index + 1
          
            self.homepage_list.append(url)
            self.index += 1
            self.size += 1
        else:
            self.homepage_list.append(url)
            self.size += 1
            self.index = self.size - 1

    def back(self, steps: int) -> str:
        if(self.index >= 0):
            if(steps >= self.index):
                self.index = 0
            else:
                self.index -= steps
        return self.homepage_list[self.index]

    def forward(self, steps: int) -> str:
        
        if(self.index < self.size - 1):
           
            if(self.index + steps >= self.size):
                print("..")
                self.index = self.size - 1
            else:
                self.index += steps
        return self.homepage_list[self.index]


def main():
    browser = BrowserHistory("leetcode.com")

    browser.visit("google.com")
    browser.visit("facebook.com")
    browser.visit("youtube.com")

    print("Index:", browser.index)
    print(browser.back(1))
    print("Index:", browser.index)

    print(browser.back(1))
    print("Index:", browser.index)

    print(browser.forward(1))
    print("Index:", browser.index)

    browser.visit("linkedin.com")
    print("Index:", browser.index)

    print(browser.forward(2))
    print("Index:", browser.index)

    print(browser.back(2))
    print("Index:", browser.index)

    print(browser.back(7))
    print("Index:", browser.index)
    print(browser.forward(2))
    print("Size:", browser.size)
    print("Index:", browser.index)
    print(browser.forward(2))
    # print("Index:", browser.index)
    # print("Size:", browser.size)


if __name__ == "__main__":
    main()