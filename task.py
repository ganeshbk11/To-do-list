class Task:
    """this is class task """
    def __init__(self,title: str,is_done:bool=False) -> None :
        """Initializes title and is_done in the first bydefault is_done is false"""
        self.title = title
        self.is_done = is_done
        
        
        
    def __str__(self) -> str:
        """this method is necessary to get a proper string output rather than just random code"""
        if self.is_done==True:
            return f"[✓] {self.title}"
        else:
            return f"[ ] {self.title}"
        
    def mark_done(self) -> None:
        """this method changes the state of task to done"""
        self.is_done = True
    
    def to_dict(self) -> dict:
        """this method converts the info to dictionary so that we cn store it in json file easily"""
        state = {
            "title":self.title,
            "is_done":self.is_done
        }
        return state
        
        
        
        