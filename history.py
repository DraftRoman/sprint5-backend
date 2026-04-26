
class History:
    def __init__(self):
        self.history = []

    def add_entry(self, entry: str):
        # self.history.append(entry)
    
        history_log = open("history.txt","a")
        history_log.write("Added to history: " + entry + "\n")
        history_log.close()

    def get_history(self) -> list:
        
        history_log = open("history.txt","r")

        for line in history_log:
            self.history.append(line.strip())
            
        return self.history
    