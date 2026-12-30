# AT_arc086_b [ABC081D] Non-decreasing

- 难度：提高+/省选−（difficulty=4）
- 标签：构造
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc086_b

## 题目描述

すぬけ君有一个长度为 $N$ 的数列 $a$，数列的第 $i$ 个数为 $a_i$（下标从 1 开始）。

他可以进行如下操作任意次：

- 操作：选择 $1$ 到 $N$ 之间的整数 $x,y$，然后将 $a_x$ 加到 $a_y$ 上。

すぬけ君希望通过 $0$ 到 $2N$ 次操作，使数列 $a$ 满足以下条件。请给出一种符合要求的操作序列。在本题的限制下，一定存在使数列满足条件的操作方法。

- 条件：$a_1 \leq a_2 \leq ... \leq a_N$。

## 输入格式

输入通过标准输入给出，格式如下：

> $N\ a_1\ a_2\ ...\ a_N$

## 输出格式

第一行输出操作次数 $m$。  
接下来的 $m$ 行中，第 $i$ 行输出第 $i$ 次操作选择的 $x$ 和 $y$，用空格隔开。只要 $0 \leq m \leq 2N$ 且经过 $m$ 次操作后 $a$ 满足条件即可视为正确答案。

## 样例

### 样例输入 #1

```text
3
-2 5 -1
```

### 样例输出 #1

```text
2
2 3
3 3
```

### 样例输入 #2

```text
2
-1 -3
```

### 样例输出 #2

```text
1
2 1
```

### 样例输入 #3

```text
5
0 0 0 0 0
```

### 样例输出 #3

```text
0
```

## 提示

## 约束条件

- $2 \leq N \leq 50$
- $-10^6 \leq a_i \leq 10^6$
- 输入均为整数

## 样例说明 1

- 第 1 次操作后，$a = (-2, 5, 4)$  
- 第 2 次操作后，$a = (-2, 5, 8)$，满足条件。

## 样例说明 2

- 第 1 次操作后，$a = (-4, -3)$，满足条件。

## 样例说明 3

- 已经满足条件。

由 ChatGPT 5 翻译

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：ARC086B

- 作者：npqenqpve（UID 413777）
- 发布时间：2022-04-05 11:21
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/gmojbk7o

### 题意：

每次操作可以选择 $(i,j)$ 使得 $a_j\gets a_j+a_i$，至多 $2\times n$ 次操作，将原序列变得单调不降。

### 思路：

考虑到如果序列非负，前缀和即可，如果序列非正，则后缀和即可，需要 $n-1$ 次操作完成。

思考如何把序列变成非负（非正）的。

如果绝对值最大的那个数 $a_i$ 原来非负（非正），则可以把每个满足 $j\ne i$ 的 $a_j$ 加上 $a_i$，使得原序列变得非负（非正），需要 $n-1$ 次操作，完成后直接前（后）缀和即可。

### 代码：

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int a[105];
struct node
{
    int v,id;
}p[105];
bool cmp(node a,node b){return a.v<b.v;};
signed main()
{
    int n;cin>>n;
    for(int i=1;i<=n;i++) cin>>a[i],p[i]=(node){a[i],i};
    sort(p+1,p+1+n,cmp);
    bool f=0;
    if(p[1].v>=0)
    {
        cout<<n-1<<"\n";
        for(int i=2;i<=n;i++) cout<<i-1<<" "<<i<<"\n";
    }
    else if(p[n].v<=0) 
    {
        cout<<n-1<<"\n";
        for(int i=n;i>=2;i--) cout<<i<<" "<<i-1<<"\n";
    }
    else 
    {
        cout<<2*n-2<<"\n";
        if(abs(p[1].v)<=p[n].v)
        {
            for(int i=1;i<=n;i++)
            {
                if(i!=p[n].id) cout<<p[n].id<<" "<<i<<"\n";
            }
            for(int i=2;i<=n;i++) cout<<i-1<<" "<<i<<"\n";
        }
        else 
        {
            for(int i=1;i<=n;i++)
            {
                if(i!=p[1].id) cout<<p[1].id<<" "<<i<<"\n";
            }
            for(int i=n;i>=2;i--) cout<<i<<" "<<i-1<<"\n";
        }
    }
    system("pause > null");
}
```

---

### 题解 2：题解 AT3720 【[ARC086B] Non-decreasing】

- 作者：灵茶山艾府（UID 266651）
- 发布时间：2020-07-13 10:59
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/6vae2uol

### 题意

给一个长度为 $N$ 的序列，每次操作可以把某个数加到一个数上，打印使序列非降的操作，要求操作数不超过 $2N$。

### 题解

如果所有数都是非负的，我们可以把第一个数加到第二个数上，然后把第二个数加到第三个数上，……。这样操作后可以使 $a_i \le a_{i+1}$，操作次数为 $N-1$。

对于所有数都是非正的情况类似，从右往左操作即可。

对于有正有负的情况，记最大值为 $max$，最小值为 $min$。若 $max>-min$，把 $max$ 加到所有负数上，则可以使所有数非负；反之类似。操作次数至多为 $N-1$。

这样就可以用至多 $2N-2$ 次操作完成要求。

### AC 代码（Golang）

```go
package main

import . "fmt"

func main() {
	var n, minI, maxI int
	Scan(&n)
	a := make([]int, n)
	for i := range a {
		Scan(&a[i])
		if a[i] < a[minI] {
			minI = i
		} else if a[i] > a[maxI] {
			maxI = i
		}
	}

	ans := [][]int{}
	d := 1 // 遍历方向
	if a[minI] < 0 && a[maxI] > 0 {
		if a[maxI] > -a[minI] {
			for i, v := range a {
				if v < 0 {
					ans = append(ans, []int{maxI + 1, i + 1})
				}
			}
		} else {
			for i, v := range a {
				if v > 0 {
					ans = append(ans, []int{minI + 1, i + 1})
				}
			}
			d = 0
		}
	} else if a[maxI] <= 0 {
		d = 0
	}
	if d == 1 {
		for i := 1; i < n; i++ {
			ans = append(ans, []int{i, i + 1})
		}
	} else {
		for i := n; i > 1; i-- {
			ans = append(ans, []int{i, i - 1})
		}
	}

	Println(len(ans))
	for _, p := range ans {
		Println(p[0], p[1])
	}
}
```

---

