import time

class Logger:
    @staticmethod
    def log(msg: str): print("\033[90m[LOG] {}: {}\033[00m".format(time.asctime(), msg))
    @staticmethod
    def error(msg: str): print("\033[91m[ERROR] {}: {}\033[00m".format(time.asctime(),msg))
    @staticmethod
    def info(msg: str): print("\033[94m[INFO] {}: {}\033[00m".format(time.asctime(),msg))
    @staticmethod
    def warn(msg: str): print("\033[93m[WARN] {}:  {}\033[00m".format(time.asctime(),msg))
    @staticmethod
    def custom(msg: str, color=95): 
        """ 
        Color Codes:\n
        red: 91\t|\t
        gray: 90 - 98\t|\t
        light gray: 99\t|\t
        green: 92\t|\t
        orange: 93\t|\t
        blue: 94\t|\t
        purple: 95\t|\t
        cyan: 96\t|\t
        white: 97\t|\t
        """
        print("\033[{}m[CUSTOM] {}: {}\033[00m".format(color, time.asctime(), msg))

