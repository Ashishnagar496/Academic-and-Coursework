#include<stdio.h>
void selection_sort(int arr[],int n){
    int minindex;
    for (int i = 0; i <=n-2; i++)  
    {
        minindex=i;
        for (int j = i+1; j <=n-1; j++)
        {
            if(arr[j]<arr[minindex]){
                minindex=j;
            }
        }
        if(minindex!=i){
            int temp=arr[i];
            arr[i]=arr[minindex];
            arr[minindex]=temp;
        }
        
    }
    
}
int main(){
    int arr[]={40,20,50,60,30,10};
    int n =sizeof(arr)/sizeof(arr[0]);
    selection_sort(arr,n);
    printf("sorted array\n");
    for (int i = 0; i < n; i++)
    {
       printf("%d ",arr[i]);
    }
    return 0;
    
}