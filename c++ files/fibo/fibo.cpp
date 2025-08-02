#include<iostream>
#include<conio.h>
using namespace std;
int main()
{
	int b=0,n1=-1,n2=1,nt=0;
	cout<<"enter the number of terms needed in fibonacci series :";
	cin>>b;
	cout<<"The fibo series upto "<<b<<" terms is "<<endl;
	for(int i=0;i<=b;i++)
	{
		nt=n1+n2;
		cout<<nt;
		n1=n2;
		n2=nt;
	cout<<endl;
	}
	
	return 0;
}
