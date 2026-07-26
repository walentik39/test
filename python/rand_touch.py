#!/usr/bin/env python3
import random
import os
import subprocess

class A:
    def fun(self):
        test = subprocess.run(["ls","-a"], stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL, encoding='utf-8')
        with open('test.md','a') as f:
            f.write(str(random.choice(test.stdout)))
if __name__=='__main__':
    a = A()
    a.fun()
