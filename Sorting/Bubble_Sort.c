#include<stdio.h>
void bubble_sort(int arr[],int n){
    for (int i = 0; i <=n-2; i++)
    {
        for (int j = 0; j < n-1-i; j++)
        {
            if(arr[j]>arr[j+1]){
                int temp=arr[j];
                arr[j]=arr[j+1];
                arr[j+1]=temp;
            }
        }
        
    }
    
}
int main(){
    int arr[]={40,20,50,60,30,10};
    int n =sizeof(arr)/sizeof(arr[0]);
    bubble_sort(arr,n);
    printf("sorted array\n");
    for (int i = 0; i < n; i++)
    {
       printf("%d ",arr[i]);
    }
    return 0;
    
}