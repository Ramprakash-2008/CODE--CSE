#include<iostream>
#include<conio.h>
#include<cmath>
using namespace std ;
int main()
{
	int n,b=0,rev=0,temp=0;
	cout<<"enter the number :";
	cin>>n;
	b=n;
	while(n!=0)
	{
		temp=n%10;
		rev+=pow(temp,3);
		n/=10;
	}
	if(b==rev)
	{
		cout<<"the number is armstong number";
	}
	return 0;
}
