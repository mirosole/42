#include"ft_list.h"

t_list *sort_list(t_list *lst, int (*cmp)(int, int)){
    t_list temp;
    t_list *current = lst;
    
    while(current && current->next){
        if((*cmp)(current->data, current->next->data) == 0){
            temp.data = current->data;
            current->data = current->next->data;
            current->next->data = temp.data;
            current = lst;
        }
        else{
            current = current->next;
        }
    }
    return lst;
}