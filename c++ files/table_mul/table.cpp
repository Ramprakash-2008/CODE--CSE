#include<iostream>
#include<conio.h>
using namespace std ;
int main()
{
int n,b;
cout<<"enter the multiplication table number: ";
cin>>n;
cout<<"enter the lower limit you needed:";
cin>>b;
for(int i=1;i<=b;i++)
{
	cout<<n<<"x"<<i<<"="<<i*n<<endl;
}
return 0;	
}
