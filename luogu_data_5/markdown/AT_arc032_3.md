# AT_arc032_3 [ARC032C] 仕事計画

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc032_3

## 题目描述

大工的チョーさん（Daiku Cho）被委托了 $N$ 个工作。第 $i$ 个工作在时刻 $a_i$ 开始，在 $b_i$ 结束。

チョーさん一次不能同时进行多个工作，因此他希望从这些工作中选择尽可能多的、时间不重叠的工作来完成。不过，他可以在一个工作结束的同时立即开始下一个工作。

如果有多种选择方式能选出最多的工作，チョーさん希望选择那些按开始时间排序后，工作编号的序列字典序最小的方案。

虽然チョーさん很擅长工作，但他不太擅长管理日程。请你帮他求出他能接下的最优工作组合。

对于长度为 $L$ 的序列 $A=\{a_1,a_2,\ldots,a_L\}$ 和 $B=\{b_1,b_2,\ldots,b_L\}$，若存在 $k(1\leq k\leq L)$，使得
- 对于 $i<k$ 有 $a_i=b_i$，
- 对于 $i=k$ 有 $a_k<b_k$，
则称 $A$ 的字典序小于 $B$。

## 输入格式

输入通过标准输入给出。

> 第 $1$ 行包含一个整数 $N$，表示チョーさん被委托的工作数。
> 接下来的 $N$ 行，每行包含两个整数 $a_i, b_i$，表示第 $i$ 个工作的开始和结束时间。数值之间用空格分隔。

- 第 $1$ 行：$N\ (1\leq N\leq 100,000)$。
- 第 $2$ 行到第 $N+1$ 行：每行两个整数 $a_i, b_i\ (0\leq a_i < b_i \leq 1,000,000)$。

## 输出格式

第 $1$ 行输出チョーさん能接下的工作的最大数量。

第 $2$ 行输出这些工作的编号（按开始时间从早到晚排序），编号之间用一个空格分隔。

请不要忘记输出末尾换行符，并且不要在末尾添加多余的空格。

## 样例

### 样例输入 #1

```text
4
0 5
0 3
3 7
5 10
```

### 样例输出 #1

```text
2
1 4
```

### 样例输入 #2

```text
5
0 5
0 3
3 7
5 10
7 12
```

### 样例输出 #2

```text
3
2 3 5
```

### 样例输入 #3

```text
8
1 5
3 9
2 5
1 2
8 10
9 11
7 15
10 14
```

### 样例输出 #3

```text
4
4 3 5 8
```

## 提示

### 样例解释 1

チョーさん最多可以选择 $2$ 个工作。有 $3$ 种选择方式：可以选择工作 $1$ 和 $4$，或者工作 $2$ 和 $3$，或者工作 $2$ 和 $4$。其中，按开始时间排序后，工作编号序列字典序最小的是选择工作 $1$ 和 $4$，因为它们的编号按开始时间排序为 $\{1,4\}$，这是字典序最小的（21:12修正）。  
![](http://arc032.contest.atcoder.jp/img/arc/032/C1.png)

由 ChatGPT 4.1 翻译

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：题解：【ARC032C】 仕事計画

- 作者：iyaang（UID 739297）
- 发布时间：2023-09-06 15:23
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5qkns2sy

[无聊的阅读体验](https://www.cnblogs.com/LittleTwoawa/p/17682415.html)

[题目链接](https://www.luogu.com.cn/problem/AT_arc032_3)

只和区间相对位置有关，先离散化。时间点上倒序贪心，设 $f_i$ 表示第 $i$ 个时间点最多能选几个区间，$g_i$ 表示在最大 $f_i$ 的前提下转移过来最小的字典序标号，可以顺便记录前驱。区间右端点可以转移到左端点，将右端点的决策存在左端点上即可。转移只有两种，继承上一个时间点的答案，选择一个区间从右端点转移过来。于是做到 $\mathcal O(n)$。

```cpp
#include<bits/stdc++.h>
#define ld long double
#define ui unsigned int
#define ull unsigned long long
#define int long long
#define eb emplace_back
#define pb pop_back
#define ins insert
#define mp make_pair
#define pii pair<int,int>
#define fi first
#define se second
#define power(x) ((x)*(x))
using namespace std;

namespace FastIO
{
    template<typename T=int> inline T read()
    {
        T s=0,w=1; char c=getchar();
        while(!isdigit(c)) {if(c=='-') w=-1; c=getchar();}
        while(isdigit(c)) s=(s*10)+(c^48),c=getchar();
        return s*w;
    }
    template<typename T> inline void read(T &s)
    {
        s=0; int w=1; char c=getchar();
        while(!isdigit(c)) {if(c=='-') w=-1; c=getchar();}
        while(isdigit(c)) s=(s*10)+(c^48),c=getchar();
        s=s*w;
    }
    template<typename T,typename... Args> inline void read(T &x,Args &...args)
    {
        read(x),read(args...);
    }
    template<typename T> inline void write(T x,char ch)
    {
        if(x<0) x=-x,putchar('-');
        static char stk[25]; int top=0;
        do {stk[top++]=x%10+'0',x/=10;} while(x);
        while(top) putchar(stk[--top]);
        if(ch!='~') putchar(ch);
        return;
    }
}
using namespace FastIO;

inline void file()
{
    freopen(".in","r",stdin);
    freopen(".out","w",stdout);
    return;
}

bool Mbe;

namespace LgxTpre
{
    static const int MAX=200010;
    static const int inf=2147483647;
    static const int INF=4557430888798830399;
    
    int n,l[MAX],r[MAX],d[MAX],cnt,now;
    int f[MAX],g[MAX],from[MAX];
    vector<pii> dec[MAX];
    
    inline void lmy_forever()
    {
    	read(n),memset(g,-1,sizeof g);
    	for(int i=1;i<=n;++i) read(l[i],r[i]),d[++cnt]=l[i],d[++cnt]=r[i];
    	sort(d+1,d+cnt+1),cnt=unique(d+1,d+cnt+1)-d-1;
    	for(int i=1;i<=n;++i) l[i]=lower_bound(d+1,d+cnt+1,l[i])-d,r[i]=lower_bound(d+1,d+cnt+1,r[i])-d,dec[l[i]].eb(mp(r[i],i));
    	for(int i=cnt;i;--i)
    	{
			for(auto [j,id]:dec[i])
			{
				if(f[i]<f[j]+1) f[i]=f[j]+1,g[i]=INF;
	    		if(f[i]==f[j]+1&&g[i]>id) g[i]=id,from[i]=j;
			}
	    	if(i!=cnt&&f[i]<f[i+1]) f[i]=f[i+1],g[i]=INF;
			if(i!=cnt&&f[i]==f[i+1]&&g[i]>g[i+1]) g[i]=g[i+1],from[i]=from[i+1];
		}
		write(f[1],'\n'),now=1,write(g[now],'~'),now=from[now];
		while(g[now]!=-1) putchar(' '),write(g[now],'~'),now=from[now];
		return puts(""),void();
	}
}

bool Med;

signed main()
{
//  file();
    fprintf(stderr,"%.3lf MB\n",abs(&Med-&Mbe)/1048576.0);
    int Tbe=clock();
    LgxTpre::lmy_forever();
    int Ted=clock();
    cerr<<1e3*(Ted-Tbe)/CLOCKS_PER_SEC<<" ms\n";
    return (0-0);
}
```

---

