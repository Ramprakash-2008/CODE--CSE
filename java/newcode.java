 import java.util.Scanner;
class Count{
    public static void main(String[] args){
        Scanner sc = new Scanner(System.in);
        System.out.println("enter the count of number");
        int n= sc.nextInt();
        System.out.println("enter the number to be displayed :");
        int m = sc.nextIn();
            for (int i=1;i<=n;i++){
                int j=0;
                while (j<i) {
               System.out.print(m);
               j++;     
                }
            System.out.print("\t");        
            }
        }
    }
