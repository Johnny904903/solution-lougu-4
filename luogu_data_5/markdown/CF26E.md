# CF26E Multithreading

- 难度：提高+/省选−（difficulty=5）
- 标签：构造, 分类讨论
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF26E

## 题目描述

给定以下并发程序：共有 $N$ 个进程，其中第 $i$ 个进程的伪代码如下：

循环执行 $n_i$ 次：
$$
\begin{aligned}
y_i &:= y\\
    y &:= y_i + 1
\end{aligned}
$$


其中 $y$ 为共享变量，其余均为进程本地变量。每行操作都是不可分割的，即进程开始执行某行时不会被中断。除此之外所有交错执行顺序都可能发生，即每个有待执行任务的进程都可能获得执行下一行代码的权利。初始时 $y = 0$。给定整数 $W$ 和 $n_i$，判断所有进程终止后是否可能出现 $y = W$ 的情况。若可能，请输出任意一个能得到该最终值的执行调度方案。

## 输入格式

第一行输入两个空格分隔的整数 $N$（$1 \leq N \leq 100$）和 $W$（$ - 10^9 \leq  W \leq 10^9$）。第二行包含 $N$ 个空格分隔的整数 $n_i$（$1 \leq  n_i \leq 1000$）。

## 输出格式

第一行输出 `Yes` 表示最终可能得到 $y = W$，否则输出 `No`。若答案为 `No` 则不需要第二行；若为 `Yes`，则在第二行输出一个空格分隔的整数列表表示能达到目标的调度方案。详见说明。

## 样例

### 样例输入 #1

```text
1 10
11
```

### 样例输出 #1

```text
No
```

### 样例输入 #2

```text
2 3
4 4
```

### 样例输出 #2

```text
Yes
1 1 2 1 2 2 2 2 2 1 2 1 1 1 1 2
```

### 样例输入 #3

```text
3 6
1 2 3
```

### 样例输出 #3

```text
Yes
1 1 2 2 2 2 3 3 3 3 3 3
```

## 提示

**【说明】**

为简化问题，假设进程代码中没有循环语句，而是将循环体代码按次数展开。进程编号从 `1` 开始。输出的整数列表表示每个步骤中执行下一条指令的进程编号。例如调度方案 `1 2 2 1 3`表示：进程 $1$ 执行第一条指令 $\to$ 进程 $2$ 连续执行前两条指令 $\to$ 进程 $1$ 执行第二条指令 $\to$ 进程 $3$ 执行第一条指令。该列表必须恰好包含 $2\times \sum\limits_{i=1}^N n_i$个数字。

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：题解：CF26E Multithreading

- 作者：To__Elysia（UID 1081746）
- 发布时间：2026-06-02 21:56
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/hs92wxs7

神秘啊。

首先操作有 $2$ 种：

1. 存档：$y_i:=y$，用 $i_1$ 表示。
2. 读档：$y:=y_i+1$，用 $i_2$ 表示。

发现如果存在操作序列 $i_1\dots j_1\dots j_2\dots i_2$，那么 $j_1,j_2$ 是不会产生任何影响的。而且如果存在操作序列 $i_1\dots j_1\dots i_2\dots j_2$，那么可以将其替换为 $j_1\dots i_1\dots i_2\dots j_2$（因为反正读的不是 $i$ 的档，什么时候存无所谓）。

有了这两个结论我们就可以替换掉所有形如 $i_1\dots j_1\dots i_2\dots j_2$ 的交叉结构，并且将所有形如 $i_1\dots j_1\dots j_2\dots i_2$ 的操作打包为一个全新的操作：增加一次 $i$ 的循环次数，对所有 $j\ne i$，增加任意次循环次数，并使 $y+1$。

进一步的，我们得到了一个全新的题目：有 $N$ 个变量，第 $i$ 个变量初始为 $n_i$。定义一次操作为选择一个 $1\le i\le N$，使 $n_i-1$，并使其余所有变量减小任意非负值。问能否正好用 $W$ 次操作使得 $N$ 个变量全部为 $0$。

设最小变量为 $n_m$，分以下几种情况讨论：

1. $\sum_{i=1}^{N}n_i<W$

显然无论如何都不可能成功。

2. $n_m\le W$

这个很简单，先在一次对 $n_m$ 的操作中将若干个变量总共减少 $\sum_{i=1}^{N}n_i-W$，之后将剩下的一个个减掉就好了。

3. $W<n_m$

发现即使在一次操作中把其它所有变量全部减为 $0$ 也不够，所以先随便找一个 $1\le i\le N$ 且 $i\ne m$，对 $n_m$ 操作，将 $n_i$ 减为 $1$，其余减为 $0$。再对 $n_i$ 操作，将 $n_m$ 减为 $W-2$，再将剩余的一个个减掉。可以发现至少需要 $2$ 次操作和 $2$ 个变量，所以若 $W<2$ 或 $N<2$ 则报告无解。

如果觉得难以理解可以配合代码食用。
```cpp
#include<bits/stdc++.h>
using namespace std;
long long N,n[110],W,minn;
int main(){
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	cout.tie(nullptr);
	cin>>N>>W;
	for(long long i=1;i<=N;++i){
		cin>>n[i];
		n[0]+=n[i];
		if(n[i]<=n[minn])
			minn=i;
	}
	if(n[0]<W||W<=(1<n[minn])||(W<n[minn]&&N==1)){
		cout<<"No\n";
		return 0;
	}
	cout<<"Yes\n";
	if(n[minn]<=W){
		cout<<minn<<' ';
		for(long long i=1;W<n[0];){
			while(i==minn||!n[i])
				++i;
			cout<<i<<' '<<i<<' ';
			--n[0],--n[i];
		}
		cout<<minn<<' ';
		--n[0],--n[minn],--W;
		for(long i=1;W;){
			while(!n[i])
				++i;
			cout<<i<<' '<<i<<' ';
			--n[0],--n[i],--W;
		}
	}
	else{
		long long m=1+(minn==1);
		cout<<minn<<' ';
		for(long long i=1;i<=N;){
			while(i<=N&&i==minn||n[i]<=(i==m))
				++i;
			if(i<=N){
				cout<<i<<' '<<i<<' ';
				--n[0],--n[i];
			}
		}
		cout<<minn<<' ';
		--n[0],--n[minn],--W;
		cout<<m<<' ';
		while(W<n[0]){
			cout<<minn<<' '<<minn<<' ';
			--n[0],--n[minn];
		}
		cout<<m<<' ';
		--n[0],--n[m],--W;
		while(W){
			cout<<minn<<' '<<minn<<' ';
			--n[0],--n[minn],--W;
		}
	}
	return 0;
}

```

---

### 题解 2：题解 CF26E 【Multithreading】

- 作者：leozhang（UID 66905）
- 发布时间：2019-05-18 14:27
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4fkuve19

一道很有趣的题...难度并不是很大，基本可以接受

显然这是一个构造问题

我们分成几类进行讨论：

首先，如果目标是非正数，那一定是不可能的（显而易见）

然后，如果目标比允许操作的和还要大，那也是不可能的

剩下的情况就不那么显然了，我们先假设有解再进行讨论

（插播一句：强烈建议食用样例！！！对正解有很大启发！！！）

首先，如果需要构造的值比所有操作数中的最小值还要小（如样例2），怎么办？

样例2给出了较为明确的思想：

我们记录两个位置，一个是最小操作数的位置，另一个随意

我们的目标是用最小操作数的位置来构造出答案

我们在第二个位置上先记录一下一开始的值，然后把剩余所有位置上多余的部分全跑完，但是把最小操作数的位置上保留足够构造出答案的操作数

然后在第二个位置上再点一次，这样就把yy更新回了1

然后在最小值的位置上记录下当前yy的值，再把第二个位置多余的操作跑完

再在最小值位置点完，就能成功构造出目标了

可是这里有一个问题：如果目标是1呢？这样做出来能构造出的目标至少是2啊！

所以如果目标是11，却没有任何一个操作数是1，那么就是无解的！

如果有呢？

那种可以和下一种情况合并

下一种情况自然就是需要构造的值比最小值要大

这样的话，最小值即使跑满也不会超标

因此我们在最小值的位置上先记录下yy，然后把别的多余的部分跑满，最后利用原来记录的位置把yy改回去，然后跑满即构造出了答案

这样就结束了

```cpp
#include <cstdio>
#include <cmath>
#include <cstring>
#include <cstdlib>
#include <iostream>
#include <algorithm>
#include <queue>
#include <stack>
int num[105];
int n,w;
int sum=0,minv=0x3f3f3f3f;
int main()
{
    freopen("brand.in","r",stdin);
    freopen("brand.out","w",stdout);
    scanf("%d%d",&n,&w);
    int posi=0;
    for(int i=1;i<=n;i++)
    {
        scanf("%d",&num[i]);
        sum+=num[i];
        if(minv>num[i])minv=num[i],posi=i;
    }
    if(w<=0||sum<w){printf("Toushui\n");return 0;}
    if(w<minv)
    {
        if(w==1){printf("Toushui\n");return 0;}
        int pp=0;
        for(int i=1;i<=n;i++)if(i!=posi&&num[i]){pp=i;num[i]--;break;}
        if(!pp){printf("Toushui\n");return 0;}
        printf("Yuyue\n");
        printf("%d ",pp);
        while(num[posi]+1>w)printf("%d %d ",posi,posi),num[posi]--;
        for(int i=1;i<=n;i++)
        {
            if(i==pp||i==posi)continue;
            while(num[i])printf("%d %d ",i,i),num[i]--;
        }
        printf("%d %d ",pp,posi);
        while(num[pp])printf("%d %d ",pp,pp),num[pp]--;
        printf("%d ",posi),num[posi]--;
        while(num[posi])printf("%d %d ",posi,posi),num[posi]--;
        printf("\n");
    }else 
    {
        printf("Yuyue\n");
        printf("%d ",posi);
        int res=sum-w;
        for(int i=1;i<=n;i++)
        {
            if(i==posi)continue;
            while(num[i])
            {
                if(res)printf("%d %d ",i,i),res--,num[i]--;
                if(!res)break;
            }
            if(!res)break;
        }
        printf("%d ",posi);
        num[posi]--;
        for(int i=1;i<=n;i++)while(num[i])printf("%d %d ",i,i),num[i]--;
        printf("\n");
    }
    return 0;
}
```

---

