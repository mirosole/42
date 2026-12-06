#include<stdlib.h>
#include<ft_list.h>
void ft_list_remove_if(t_list **begin_list,void *data_ref,int (*cmp)()){
    t_list **current;
    t_list *tmp;

    if(begin_list == NULL || cmp == NULL){
        return;
    }
    current = begin_list;
    while(*current){
        if(cmp((*current)->data, data_ref) == 0){
            tmp = *current;
            *current = tmp->next;
            free(tmp);
        }
        else{
            current = &(*current)->next;
        }
    }   
}