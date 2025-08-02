#include<iostream>
#include<conio.h>
using namespace std;
int main()
{
	int n,b=0,temp=0,rev=0;
	cout<<"enter the number :";
	cin>>n;
	b=n;
	while(n!=0)
	{
		temp=n%10;
		rev=rev*10+temp;
		n/=10;
	}
	cout<<"the reverse of "<<b <<" is"<<rev;
	
}
