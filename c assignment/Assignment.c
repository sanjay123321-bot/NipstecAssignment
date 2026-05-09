#include<stdio.h>
int main()
{
    int phy, chem, maths, cs, eng, phe;
    int total, percentage;

    printf("Enter your physics marks:");
    scanf("%d",&phy);
    if(phy>=0 && phy<=100)
    {
        printf("Enter your chemistry marks:");
        scanf("%d",&chem);
        if(chem>=0 && chem<=100)
        {
            printf("Enter your maths marks:");
            scanf("%d",&maths);
            if(maths>=0 && maths<=100)
            {
                printf("Enter your cs marks:");
                scanf("%d",&cs);
                if(cs>=0 && cs<=100)
                {
                    printf("Enter your english marks:");
                    scanf("%d",&eng);
                    if(eng>=0 && eng<=100)
                    {
                        printf("Enter your PHE marks:");
                        scanf("%d",&phe);
                        if(phe >=0 && phe<=100)
                        {
                            printf("\nMarks entered!!!\n");

                            total=phy+chem+maths+cs+eng+phe;
                            percentage=total/6;

                            printf("Total marks are:%d\n",total);
                            printf("percentage is:%d",percentage);
                            if(percentage>80 && percentage<=100)
                            {
                                printf("grade a");

                            }
                            else if (percentage>60 && percentage<=80)
                            {
                                printf("grade b");
                            }
                            else if(percentage>=50 && percentage<=60)
                            {
                                printf("grade c");
                        }
                        else{
                            printf("fail");
                        }
                        }
                        else
                        {
                            printf("Wrong input. Marks can't be greater than 100");
                        }
                    }
                    else
                    {
                        printf("Wrong input. Marks can't be greater than 100");
                    }
                    
                }
                else
                {
                    printf("Wrong input. Marks can't be greater than 100");
                }

            }
            else
            {
                printf("Wrong input. Marks can't be greater than 100");
            }
        }
        else
        {
            printf("Wrong input. Marks can't be greater than 100");
        }
    }
    else
    {
        printf("Wrong input. Marks can't be greater than 100");
    }
    
    return 0;
}