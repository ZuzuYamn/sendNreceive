/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_lstadd_back.c                                   :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: jyammine <jyammine@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/11/12 16:21:27 by jyammine          #+#    #+#             */
/*   Updated: 2026/11/12 16:54:51 by jyammine         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "libft.h"

void	ft_lstadd_back(t_list **lst, t_list *new)
{
	t_list	*last;

	if (!new)
		return ;
	last = ft_lstlast(*lst);
	if (!last)
	{
		*lst = new;
		return ;
	}
	last->next = new;
	return ;
}
// int main()
// {
// 	t_list *lst;
// 	lst = NULL;
// 	ft_lstadd_front(&lst, ft_lstnew("second"));
// 	ft_lstadd_front(&lst, ft_lstnew("first"));
// 	ft_lstadd_back(&lst, ft_lstnew("third"));
// 
// 	while(lst)
// 	{
// 		printf("%s \n", (char *)lst->content);
// 		lst = lst->next;
// 	}
// }