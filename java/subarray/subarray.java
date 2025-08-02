import java.io.*;
import java.util.Scanner;
class Array{
    public static void main(String[] args){
    int[] a={0,1,2,3,4,5,6,7,8,9};
    int i,j;
    for(i=0;i<10;i++){
        for(j=i+1;j<10;j++){
          if(a[i]+a[j]==9){
            System.out.println("the sum of"+a[i]+","+a[j]+"is 9");
          }  
        }
    }
}
}