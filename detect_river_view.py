import os
import argparse

#""
# use --file args along with input file path to get input from file or you can enter manula mode with specifying any args
# ""

#""Set of custom error handling functions ""
class PathnotExists(Exception):
    def __init__(self,path):
        self.path=path
    def __str__(self):
        return f"given path {self.path} does not exists"
class FilenotExists(Exception):
    def __init__(self,path):
        self.path=path
        
    def __str__(self):
        return f"file does not exists on {self.path}"
class EmptystackError(Exception):
    def __str__(self):
        return "Cannot pop/seek as stack is empty"
class InputValueError(Exception):
    def __str__(self):
        return "Invalid test case format or missing data."
#""
# Building detection class for initialization of stack and result list and other stack operation methods
# ""
class Buildingdetection:
    def __init__(self):
        self.st=[]
        self.res=[]

    def isStackEmpty(self,arr):
        return len(arr)==0

    def appendStack(self,stack,element):
        stack.append(element)

    def popStack(self,stack):
        if len(stack)>0:
            return stack.pop()
        
        raise EmptystackError()
    def seekStack(self,h,stack):
        if len(stack)>0:
            return h[stack[-1]]
        
        raise EmptystackError()


#"" The Building Detection method implements logic of Monotonic stack to keep track of last seen max building within set of descreasing series of height from right to left
# 
#  If given array is [1,2,3,4,1,2,4] -> last element index is pushed to the stack for comparion then the whole height array is scanned from right to left. 
#  whenever element larger that current max is detected current large elemnt index is pushed to result and the next max element index is pushed into stack
# 
# ""

    def buildingDetection(self,h):
        n=len(h)
        if n>1:
            self.appendStack(self.st,n-1)
            # height array is scanned from right to left
            for i in range(n-2,-1,-1):
                # checks if current element in stack is less than height[i] perform pop from stack and append last element to result array
                if self.seekStack(h,self.st)<h[i]:
                    while len(self.st)>1 and self.seekStack(h,self.st)<h[i]:
                        self.popStack(self.st)
                    if not self.isStackEmpty(self.st) and len(self.st)<2:
                        self.appendStack(self.res,self.popStack(self.st))
                self.appendStack(self.st,i)
            if not self.isStackEmpty(self.st):
                self.appendStack(self.res,self.st[0])
                
        elif n!=0:
            self.appendStack(self.res,n-1)      
                
        return self.res
#""
# Outputtofile method handles writing output to specified file name
# ""
def outputToFile(resList):
    path=os.path.join(os.getcwd(),'testbridge')
    try:
        os.mkdir(path)
    except FileExistsError:
        print(f"Directory {path} already exists")
    file_name = "outputPS02.txt"
    file_path=os.path.join(path,file_name)
    try:
        with open(file_path,'w') as f_obj:
            for itm in resList:
                f_obj.write(str(itm) +"\n")
            print("Output is written to file successfully")
    except IOError as e:
        print(f"Error occured while writing to file {e}")

#""
# getinputbyfile method handles reading input from specified file path
# ""       
def getInputbyFile(file_path):
    try:

        file_p=os.path.abspath(file_path)
        testcaseList=[]
        if os.path.exists(file_p):
            
                _file = file_p
                
                n=0
                with open(_file,'r') as f_obj:
                    cnt=f_obj.readlines()
                    n=int(cnt[0].strip())
                    for i in range(1,len(cnt),2):
                        if i+1<len(cnt):
                            try:
                                inp_list=list(map(int,cnt[i].split(',')))
                                expected_list=list(map(int,cnt[i+1].split(',')))
                                testcaseList.append([inp_list,expected_list])  
                            except Exception as e:
                                print(f"Invalid test case is detected : {e}")   
                                continue
                    
                
                return [n,testcaseList]
        else:
            raise FilenotExists(str(os.path.dirname(file_path)))
                

    except ValueError:
        print(InputValueError())
    except Exception as e:
        raise e

#""Main execution method""
def executionBlock(n,testcaseList):
    resToText=[]
    for i in range(n):
        riverView=Buildingdetection()
        if testcaseList[i] and len(testcaseList[i])>1:
            res=riverView.buildingDetection(testcaseList[i][0])
            res.sort()
        
            resToText.append(res)

        else:
            print("Testcase not present")
    outputToFile(resToText)

#""
# Main Driver code
# ""

def main():
    parser = argparse.ArgumentParser(description="River View Building Detector")
    parser.add_argument('--file', type=str, help='Path to input test case file')
    args = parser.parse_args()

    if args.file:
        try:

            n,testcaseList=getInputbyFile(args.file)
            if not testcaseList:
                raise InputValueError()
            else:
                executionBlock(n,testcaseList)
        except TypeError as e:
            print(f"Exiting the program due to {e}")
        except Exception as e:
            print(f"unexpected error has occured: {e}")
    else:
        while True:
            testcaseList=[]
            try:
                n=int(input("enter number of testcase : "))
                for i in range(n):
                    inp_lst=list(map(int,input('enter input height value (comma seperated): ').split(',')))
                    exp_lst=list(map(int,input('enter expected indices value (comma seperated): ').split(',')))
                    testcaseList.append([inp_lst,exp_lst])
                    
                break
            except ValueError:
                raise InputValueError()
            except Exception as e:
                print(f"Unexpected error has occured : {e}")
            
        executionBlock(n,testcaseList)


if __name__=="__main__":
    main()
    
        
       
 