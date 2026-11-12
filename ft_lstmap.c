/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_lstmap.c                                        :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: jyammine <jyammine@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/11/12 17:27:06 by jyammine          #+#    #+#             */
/*   Updated: 2026/11/12 17:54:35 by jyammine         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "libft.h"

static t_list	*lstmap_helper(void *co, t_list *new_lst, void (*del)(void *))
{
	t_list	*node;

	node = ft_lstnew(co);
	if (!node)
	{
		del(co);
		ft_lstclear(&new_lst, del);
		return (NULL);
	}
	return (node);
}

t_list	*ft_lstmap(t_list *lst, void *(*f)(void *), void (*del)(void *))
{
	t_list	*new_lst;
	t_list	*node;
	t_list	*tail;
	void	*content;

	if (!lst || !f || !del)
		return ;
	new_lst = NULL;
	node = NULL;
	while (lst)
	{
		node = lstmap_helper(f(lst->content), new_lst, del);
		if (!node)
			return (NULL);
		if (!new_lst)
			new_lst = node;
		else
			tail->next = node;
		tail = node;
		lst = lst->next;
	}
	return (new_lst);
}
