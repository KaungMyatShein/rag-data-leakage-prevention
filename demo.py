from security import *
import json
if __name__ == "__main__":
    print(json.dumps({'staff': context('payroll', {'staff'}), 'hr': context('payroll', {'hr'})}, indent=2))
