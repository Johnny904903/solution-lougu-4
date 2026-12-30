# AT_arc134_d [ARC134D] Concatenate Subsequences

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc134_d

## 题目描述

给定一个长度为 $2N$ 的数列 $a$。

すぬけ君打算用 $(1,2,\ldots,N)$ 的**非空**（不一定连续）子序列 $x=(x_1,x_2,\ldots,x_k)$，来构造一个新的数列。构造方式为：取 $a$ 的第 $x_1$、$x_2$、$\ldots$、$x_k$ 项，以及第 $x_1+N$、$\ldots$、$x_k+N$ 项，按顺序连接，得到新的数列。

请你求出すぬけ君可以构造出的所有数列中，字典序最小的那个。

什么是数列的字典序？对于两个不同的数列 $S$ 和 $T$，判断大小的算法如下：

记 $S$ 的第 $i$ 项为 $S_i$。若 $S$ 的字典序小于 $T$，记作 $S < T$，大于则记作 $S > T$。

1. 取 $S$ 和 $T$ 中较短的那个数列的长度为 $L$。依次比较 $i=1,2,\ldots,L$ 时 $S_i$ 和 $T_i$ 是否相等。
2. 如果存在 $S_i \neq T_i$，取最小的这样的 $i$ 为 $j$，比较 $S_j$ 和 $T_j$，若 $S_j$ 比 $T_j$ 小，则 $S < T$，大则 $S > T$，算法结束。
3. 如果所有 $S_i = T_i$，则比较数列长度，短的字典序小，长的字典序大，算法结束。

## 输入格式

输入从标准输入读入，格式如下：

> $N$ $a_1$ $a_2$ $\cdots$ $a_{2N}$

## 输出格式

请输出すぬけ君可以构造出的所有数列中，字典序最小的那个。

## 样例

### 样例输入 #1

```text
3
2 1 3 1 2 2
```

### 样例输出 #1

```text
1 2
```

### 样例输入 #2

```text
10
38 38 80 62 62 67 38 78 74 52 53 77 59 83 74 63 80 61 68 55
```

### 样例输出 #2

```text
38 38 38 52 53 77 80 55
```

### 样例输入 #3

```text
12
52 73 49 63 55 74 35 68 22 22 74 50 71 60 52 62 65 54 70 59 65 54 60 52
```

### 样例输出 #3

```text
22 22 50 65 54 52
```

## 提示

### 数据范围

- 所有输入均为整数。
- $1 \leq N \leq 10^5$
- $1 \leq a_i \leq 10^9$

### 样例解释 1

- 取 $x = (2)$ 时，构造出的数列为 $(1,2)$，这是字典序最小的。

由 ChatGPT 4.1 翻译

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：[ARC134D] Concatenate Subsequences 题解

- 作者：灵茶山艾府（UID 266651）
- 发布时间：2023-10-20 13:55
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/mc9zqw0d

设输入的数组为 $A$。对于**字典序最小子序列问题**，通常用单调栈解决：从左往右遍历 $A$，把 $A[i]$ 入栈，入栈前，把栈中大于 $A[i]$ 的数都弹出。这样最后可以得到一个字典序最小且递增的序列。

求出 $A$ 的前 $n$ 个数的最小字典序，记作数组 $a$。此时后 $n$ 个数中的剩余元素，记作数组 $b$。

那么当前剩余元素组成的序列就是 $a+b$。接下来，看看能否得到比 $a+b$ 更小的字典序。

下面的讨论，下标从 $0$ 开始。

设 $\textit{mn}$ 为满足 $a[i]=a[0]$ 的 $b[i]$ 的最小值，分类讨论：

- 如果 $\textit{mn}\le a[0]$，例如 $a=[2,2,3,3],\ b=[3,1,2,4]$，我们只需要保留 $a[1]$ 和 $b[1]$ 即可，组成最小字典序 $[2,1]$。
- 如果 $\textit{mn}> a[0]$，继续分类讨论：
    - 例如 $a=[2,2,2,4,4,5,6],\ b=[4,3,\cdots]$，无论 $\cdots$ 是什么数，我们都可以把 $a$ 中 $4$ 以及后面的数字去掉，从而得到更小的字典序。
    - 例如 $a=[2,2,2,4,4,5,6],\ b=[4,7,\cdots]$，无论 $\cdots$ 是什么数，我们都可以把 $a$ 中 $5$ 以及后面的数字去掉，从而得到更小的字典序。注意不能去掉 $a$ 中 $4$ 以及后面的数字，那样会得到更大的字典序。
    - 为避免复杂的分类讨论，我们可以直接算出 $a$ 中去掉 $\ge b[0]$ 和 $> b[0]$ 后剩余的序列，哪个字典序更小，就是答案。

```py
from bisect import bisect_left, bisect_right

n = int(input())
A = list(map(int, input().split()))

a, b = [], []
for x, y in zip(A[:n], A[n:]):
    while a and x < a[-1]:
        a.pop()
        b.pop()
    a.append(x)
    b.append(y)

i = bisect_right(a, a[0])
mn = min(b[:i])
if mn <= a[0]:
    print(a[0], mn)
    exit()

l = bisect_left(a, b[0])
r = bisect_right(a, b[0])
print(*min(a[:l] + b[:l], a[:r] + b[:r]))
```

时间复杂度：$\mathcal{O}(n)$。

---

### 题解 2：题解：AT_arc134_d [ARC134D] Concatenate Subsequences

- 作者：_ChiFAN_（UID 520748）
- 发布时间：2025-03-29 10:51
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/j22od1wd

什么神秘分讨。

首先确定第一位，不难发现是 $\min_{i=1}^n a_i$。

也就是前 $n$ 个的最小值位置一定选一个，记这些位置集合为 $S$，假若 $\min_{(i-n) \in S}a_i \leq \min_{i=1}^n a_i$，那么你直接选 $\min_{i=1}^n a_i,\min_{(i-n) \in S}a_i$ 一定是最优解。

否则你一定会选择所有最小值位置，然后你会从最后一个最小值位置后面开始选，注意到你在前半段剩下的部分中选出来的数总是前半段剩下的部分的最小字典序子序列的子序列（这里认为空字符字典序最大），不妨先用单调栈把这个求出来。

不妨令 $s=\min_{i \in S}i+n$，对于求出来的这个子序列，其小于 $s$ 的部分必选，大于 $s$ 的部分必不选，于是我们只需要来决策等于 $s$ 的部分选不选。

假若目前已经确定的后半段必选部分为 $T$，显然 $T$ 应当行如 $s,s,s,\dots ,s,a,b,c\dots$，我们考察 $a,s$ 的大小关系，假若 $a<s$，那么我们希望尽快到 $a$，于是等于 $s$ 的部分一定不会选，如果 $a>s$，我们希望尽量慢地填到 $a$，于是一定会选全部等于 $s$ 的部分，如果 $a$ 根本不存在，因为实际上空字符字典序最小，还是等于 $s$ 的部分一定不会选。

时间复杂度 $O(n)$。


```cpp
#include<bits/stdc++.h>
using namespace std;
const int maxn = 2e5+114;
int a[maxn],n;
int vis[maxn];
int minv;
int mv;
int stk[maxn],tp;
int main(){
    ios::sync_with_stdio(0);
    cin.tie(0),cout.tie(0);
    cin>>n;
    for(int i=1;i<=n;i++) cin>>a[i];
    for(int i=1;i<=n;i++) cin>>a[i+n];
    minv=1e9+1;
    for(int i=1;i<=n;i++) minv=min(minv,a[i]);
    mv=1e9+1;
    for(int i=1;i<=n;i++){
        if(a[i]==minv){
            mv=min(mv,a[i+n]);
        }
    }
    if(mv<=minv){
        cout<<minv<<" "<<mv<<"\n";
    }else{
        int s,e;
        for(int i=1;i<=n;i++){
            if(a[i]==minv){
                s=i;
                break;
            }
        }
        for(int i=1;i<=n;i++){
            if(a[i]==minv){
                vis[i]=1;
                e=i;
            }
        }
        for(int i=e+1;i<=n;i++){
            if(tp==0) stk[++tp]=i;
            else{
                while(a[stk[tp]]>a[i]&&tp>0) tp--;
                stk[++tp]=i;
            }
        }
        vector<int> vec;
        while(a[stk[tp]]>=a[s+n]&&tp>0){
            if(a[stk[tp]]==a[s+n]) vec.push_back(stk[tp]);
            tp--;
        }
        for(int i=1;i<=tp;i++) vis[stk[i]]=1;
        bool flag=false;
        int lst=0;
        for(int i=1;i<=n;i++){
            if(vis[i]==1){
                if(lst==0) lst=a[i+n];
                else if(a[i+n]>lst){
                    flag=true;
                    break;
                }else if(a[i+n]<lst) break;
            }
        }
        if(flag==true){
            for(int x:vec) vis[x]=1;
        }
        for(int i=1;i<=n;i++){
            if(vis[i]==1) cout<<a[i]<<' ';
        }
        for(int i=1;i<=n;i++){
            if(vis[i]==1) cout<<a[i+n]<<' ';
        }
    }  
    return 0;
}
```

---

### 题解 3：ARC134D 题解

- 作者：EuphoricStar（UID 275273）
- 发布时间：2023-05-04 13:13
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/mumkl3wk

我一年前甚至不会做/qd

发现 $a_{x_1}$ 为 $k = \min\limits_{i=1}^n a_i$ 时最优。然后开始分类讨论：

- 如果 $\min\limits_{a_i = k} a_{i+n} \le k$，答案为 $(k, \min\limits_{a_i = k} a_{i+n})$。这是因为如果再选一个 $k$ 肯定不优。
- 否则我们肯定尽可能先把 $k$ 选完。接下来讨论最后一个 $k$ 的位置直到 $n$ 还能不能再选。设 $p$ 为第一个 $a_p = k$ 的位置。
	- 每次选的数要保证 $\le a_{p+n}$ 且是当前区间内的最小值，不然不优。
   - 当当前区间内最小值 $= a_{p+n}$ 时有些特殊。如果 $a_{p+n}$ 大于它后面被选的第一个 $\ne a_{p+n}$ 的数，或者它后面不存在 $\ne a_{p+n}$ 的数，那么选了这个区间最小值也不优。

实现时使用 ST 表查询区间最小值，复杂度 $O(n \log n)$。

[code](https://atcoder.jp/contests/arc134/submissions/41155823)

---

### 题解 4：题解：AT_arc134_d [ARC134D] Concatenate Subsequences

- 作者：Network_Flow（UID 673517）
- 发布时间：2025-10-20 21:49
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/15ew337l

显然第一个数一定是 $\min_{i=1}^n a_i$，记满足条件的下标集合为 $S$。

然后进行分讨。如果有 $\min_{i \in S} a_{i+n}<a_i$，则一定只选 $\min_{i \in S} a_{i+n}$ 和 $\min_{i \in S} a_i$。

否则，一定会把集合 $S$ 内的所有数都选上。然后考虑最后一个最小值之后的部分。显然这一部分选的数单调递增，否则不优。所以可以用单调栈处理出来，前面那一部分也可以合并处理。

如果 $a_i<a_{S_1+n}$，即这个点比后 $n$ 个数要对应选的第一个还小，则一定要选上。但是如果等于，很难确定选或不选。假设现在选的数列是 $[1,1,4,3]$，有一个 $4$ 要加入，则是不优的。但如果数列是 $[1,1,4,5]$ 则此时应该需要加入。

为了避免更多分类讨论，直接处理出 $a_i<a_{S_1+n}$ 和 $a_i \le a_{S_1+n}$ 两类情况，直接比较字典序大小即可输出。
```cpp
#include <iostream>
#include <cstdio>
#include <vector>
#define ll long long
#define N 200005
#define INF (ll)1e18
#define PII pair<ll, ll>
#define lowbit(x) x&(-x)

using namespace std;
inline ll rd(){
    ll res=0, f=1;
    char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-') f=-1;ch=getchar();}
    while(ch>='0'&&ch<='9') res=(res<<3)+(res<<1)+(ch^48), ch=getchar();
    return (f>0?res:-res);
}
ll n, a[N], b[N], mn=INF, s[N], top, c[N], d[N];
vector<ll> res1, res2, ans1, ans2;
bool check(){
    ll m=ans1.size(), k=ans2.size();
    for(int i=0; i<min(m, k); i++) if(ans1[i]!=ans2[i]) return ans1[i]<ans2[i];
    return m<k;
}
int main(){
    n=rd();
    for(int i=1; i<=n; i++) a[i]=rd();
    for(int i=1; i<=n; i++) b[i]=rd();
    for(int i=1; i<=n; i++){
        while(top&&a[s[top]]>a[i]) top--;
        s[++top]=i;
    }
    for(int i=1; i<=top; i++) c[i]=a[s[i]], d[i]=b[s[i]];
    for(int i=1; i<=top; i++) if(c[i]==c[1]) mn=min(mn, d[i]);
    if(mn<=c[1]) return printf("%lld %lld\n", c[1], mn)&0;
    for(int i=1; i<=top; i++){
        if(c[i]<=d[1]) res1.push_back(i);
        if(c[i]<d[1]) res2.push_back(i);
    }
    for(auto p:res1) ans1.push_back(c[p]); for(auto p:res1) ans1.push_back(d[p]); 
    for(auto p:res2) ans2.push_back(c[p]); for(auto p:res2) ans2.push_back(d[p]); 
    if(check()) for(auto p:ans1) printf("%lld ", p);
    else for(auto p:ans2) printf("%lld ", p);

    return 0;
}
```

---

### 题解 5：题解：AT_arc134_d [ARC134D] Concatenate Subsequences

- 作者：include13_fAKe（UID 490484）
- 发布时间：2026-03-27 21:32
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/fvt08mfr

想不到思路又半天调代码的人估计只有我了。

首先一上来应该选择最小的 $a_i$。（$1\le i\le n$）

如果存在任意的最小的 $a_i,a_{i+n}<a_i$，就输出这里面 $a_{i+n}$ 最小的一组即可。

否则考虑先把所有 $a_i$ 最小的地方选完。然后后面的 $i\le n$ 的部分明显应当单调递增。最大只能取到第一个最小值对应的 $a_{i+n}$ 的值。

可以取等的条件就是最小 $a_i$ 对应的 $a_{i+n}$ 的第一次值的变化是变大的。建议手玩一下。

时间复杂度 $O(n)$。

```cpp
#include<bits/stdc++.h>
#define int long long
#define mp(a,b) make_pair(a,b)
using namespace std;

inline int read(){
	int a=0,b=1;
	char c=getchar();
	while(!isdigit(c)){
		if(c=='-')	b=-1;
		c=getchar();
	}
	while(isdigit(c)){
		a=(a<<1)+(a<<3)+(c-'0');
		c=getchar();
	}
	return a*b;
} 
inline void write(int x){
	if(x<0)	putchar('-'),x=-x;
	if(x>=10)	write(x/10);
	putchar(x%10+48);
}
inline void write1(int x){
	write(x),putchar(' ');
}
inline void write2(int x){
	write(x),putchar('\n');
}
const int N=5*114514;
int n;
int a[N],b[N],c[N];
int stk[N],stk_idx;
#undef int
int main(){
	#define int long long
//	freopen(".in","r",stdin);
//	freopen(".out","w",stdout);
	n=read();
	int x=1e18,y=1e18,lst=0;
	for(int i=1;i<=n;i++){
		a[i]=read(),x=min(x,a[i]);
	}
	for(int i=1;i<=n;i++){
		b[i]=read();
		if(a[i]==x)	y=min(y,b[i]),lst=i,c[i]=1;
	}
	int _=0;
	int _1=1;
	for(int i=n;i>=1;i--){
		if(a[i]==x){
			if(_!=b[i]&&_!=0){
				if(_<b[i])	_1=1;
				else if(_>b[i])	_1=0;
			}
//			cout<<'&'<<i<<' '<<_<<' '<<b[i]<<' '<<_1<<endl;
			_=b[i];
		}	
	}
//	if(_1)	cout<<"谭总的世界-053"<<endl;
//	if(_1)	_=-1e18;
	if(y<x){
		write1(x),write2(y);
		return 0;
	}
	for(int i=lst+1;i<=n;i++){
		if((_1==0&&a[i]<=_)||(_1==1&&a[i]<_)){
			while(stk_idx&&a[stk[stk_idx]]>a[i])	stk_idx--;
			stk[++stk_idx]=i;
		}
	}
	for(int i=1;i<=stk_idx;i++)	c[stk[i]]=1;
	for(int i=1;i<=n;i++){
		if(c[i]){
			write1(a[i]);
//			putchar('\n');
		}	
	}
//	putchar('\n');
	for(int i=1;i<=n;i++)	if(c[i]){
		write1(b[i]);
//		putchar('\n');
	}	
	putchar('\n');
	return 0;
}//重振绵中荣光我辈义不容辞，重振四川荣光我辈义不容辞！ 
```

唉，NOIP2026 的备赛时间已经过了 $1/3$ 了……

---

