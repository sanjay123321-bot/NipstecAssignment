//calculator program in c++
#include<iostream>
using namespace std;
int main()
{

int num1,num2,total,subtract,multiply,divide;
cout<<"enter the first number ";
cin>>num1;
cout<<"enter the second number ";
cin>>num2;
total=num1+num2;
subtract=num1-num2;
multiply=num1*num2;
divide=num1/num2;
cout<<"first value is :"<<num1<<endl;
cout<<"second value is :"<<num2<<endl;
cout<<"total is :"<<total<<endl;
cout<<"subtract is :"<<subtract<<endl;
cout<<"multiply is :"<<multiply<<endl;
cout<<"divide is :"<<divide<<endl;

return 0;


}