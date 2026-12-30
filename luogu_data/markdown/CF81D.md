# CF81D Polycarp's Picture Gallery

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF81D

## 题目描述

Polycarp 不仅喜欢拍照，还喜欢向朋友们展示他的照片。他最近在自己的网站上安装了一个可以滚动显示 $n$ 张照片的小部件。每一时刻，这个小部件恰好显示一张照片，并提供查看上一张或下一张的选项。从第一张照片可以切换到第二张或第 $n$ 张，从第二张可以切到第三张或第一张，以此类推。因此，照片的切换是循环进行的。

Polycarp 有 $m$ 个相册，第 $i$ 个相册中有 $a_{i}$ 张照片。Polycarp 想要挑选 $n$ 张照片，并将它们放到新小部件中。为了让网站访客浏览照片更加有趣，他打算让任意两个来自同一相册的照片不会相邻（每张照片恰好有两个相邻的照片，第一张照片的相邻照片是第二张和第 $n$ 张）。

请帮助 Polycarp 设计一个相册展示。请从他的照片中挑选 $n$ 张，并以某种顺序排列，使得没有两张来自同一相册的照片相邻（包括环状相邻）。

## 输入格式

第一行包含两个整数 $n$ 和 $m$（$3 \leq n \leq 1000$，$1 \leq m \leq 40$），表示小部件上显示的照片数量和相册数量。  
第二行包含 $m$ 个整数 $a_1, a_2, \ldots, a_m$（$1 \leq a_i \leq 1000$），表示每个相册中的照片数量。

## 输出格式

如果无解，输出单个数字 $-1$。否则输出 $n$ 个整数 $t_1, t_2, \ldots, t_n$，其中 $t_i$ 表示小部件上第 $i$ 张照片来自第几个相册。相册按照输入顺序从 $1$ 开始编号。如果有多种方案，可以输出任意一种。

## 样例

### 样例输入 #1

```text
4 3
1 3 5
```

### 样例输出 #1

```text
3 1 3 2
```

### 样例输入 #2

```text
10 2
5 5
```

### 样例输出 #2

```text
2 1 2 1 2 1 2 1 2 1
```

### 样例输入 #3

```text
10 3
1 10 3
```

### 样例输出 #3

```text
-1
```

## 提示

由 ChatGPT 5 翻译

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：题解：CF81D Polycarp's Picture Gallery

- 作者：Cuanxing（UID 1174920）
- 发布时间：2025-10-20 20:21
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/hu74usij

## CF81D Polycarp's Picture Gallery
首先忽略环状（即不考虑 $n$ 与 $1$ 是否相同），结论：每次一定先摆当前照片数量最多且不同于上一次的照片。因为如果不摆最多的，最后有可能会出现仅剩一种的情况，这样就没法摆了，所以我们的目的是让所有数量在某一时刻所有照片数量全部相同，之后就可以各放一张直到摆满。

现在考虑最后一张与第一张相同的情况该如何避免，上面说了，在某一时刻数量会全部相同，所以若我们现在摆的编号形如 `a...abcbcacba`，可以发现我们只用把末尾的 `a` 与前面一个 `b` 或 `c` 交换就可以了（因为一定可以构造形如 `a...abcabcabc` 这样的答案）。当然还有可能无法交换，这样就一定无解了。

```
#include<bits/stdc++.h>
using namespace std;
int n,m,ans[1005];
struct node
{
	int x,id;
}a[1005];
bool cmp(node x,node y)
{
	return x.x>y.x;
}
int main()
{
	cin>>n>>m;
	for(int i=1;i<=m;i++)
	{
		cin>>a[i].x;
		a[i].id=i;
	}
	int lst=0;
	for(int i=1;i<=n;i++)
	{
		sort(a+1,a+1+m,cmp);
		int f=0;
		for(int j=1;j<=m;j++)
		{
			if(!a[j].x||a[j].id==lst) continue;
			f=1;a[j].x--;
			ans[i]=a[j].id;lst=a[j].id;
			break;
		}
		if(!f)
		{
			cout<<-1;
			return 0;
		}
	}
	if(ans[n]==ans[1])
    {
        for(int i=1;i<=m;i++)
        {
            if(a[i].x&&a[i].id!=ans[n]&&a[i].id!=ans[n-1])
            {
                ans[n]=a[i].id;
                break;
            }
        }
        if(ans[n]==ans[1])
        {
            for(int i=2;i<n;i++)
            {
                if(ans[n]==ans[i]||ans[n]==ans[i-1]||ans[n]==ans[i+1]||ans[i]==ans[n-1]) continue;
                swap(ans[n],ans[i]);
                break;
            }
        }
    }
    if(ans[n]==ans[1])
    {
        cout<<-1;
        return 0;
    }
	for(int i=1;i<=n;i++) cout<<ans[i]<<' ';
	return 0;
}

---

