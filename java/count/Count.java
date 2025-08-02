import java.util.Scanner;
class Count{
    public static void main(String[] args){
        Scanner sc = new Scanner(System.in);
        System.out.println("enter the count of number");
        int n= sc.nextInt();
            for (int i=1;i<=n;i++){
                int j=0;
                while (j<i) {
               System.out.print(9);
               j++;     
                }
            System.out.print("\t");        
            }
        }
    }
