# CF73E Morrowindows

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF73E

## 题目描述

Vasya 正在玩《The Elder Trolls III: Morrowindows》。他在背包里有一大堆物品，不过，这些物品的数量没有上限。Vasya 并不知道物品的实际数量，但他确定不少于 $2$ 件且不超过 $x$ 件物品在他的背包中。游戏出现了一个新补丁，可以以 $n$ 种不同的模式查看背包。以模式 $i$ 展示时，会将所有物品分页，每一页（除了最后一页可能例外）恰好显示 $a_{i}$ 个物品。此外，每种模式都会显示完整的列表需要 $b_{i}$ 页。很棒！或许这些信息足够让 Vasya 找出需要的物品数量了。而且，更有趣的是，Vasya 至少需要查看多少种模式，才能唯一确定他的背包里有多少件物品呢？

Vasya 不能利用在某种模式下查看背包所得的信息来决定接下来的选择。也就是说，Vasya 必须先选定要查看的模式集合，然后一次性查看所有结果，由此判断具体的物品数量。

现在已知所有 $a_{i}$、$x$，假设 Vasya 足够聪明。请你判断他能否唯一确定背包中物品的数量；如果可以，输出所需的最少模式数；如果无法唯一确定，请输出 $-1$。

## 输入格式

第一行包含两个整数 $n$ 和 $x$（$0 \leq n \leq 10^{5},\ 2 \leq x \leq 10^{9}$）。  
第二行包含 $n$ 个整数 $a_{i}$（$1 \leq a_{i} \leq 10^{9}$）。所有 $a_{i}$ 中可能有重复。

## 输出格式

输出唯一确定背包中物品所需的最少模式数。如果无解，输出 $-1$。

## 样例

### 样例输入 #1

```text
2 4
2 3
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
1 4
2
```

### 样例输出 #2

```text
-1
```

## 提示

在第二个样例中，Vasya 无法唯一确定物品数量，因为 $3$ 个物品与 $4$ 个物品都可以在两页中显示出来。

由 ChatGPT 5 翻译

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：CF73E Morrowindows 题解

- 作者：strlen_s_（UID 186240）
- 发布时间：2023-12-03 12:59
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/z9zxsv6p

根据题目，我们可以发现以下性质：

倘若 $a$ 中有 $1$，则一定有解。

对于一个 $x$ 不为 $2$ 的情况，且 $a$ 中无 $1$，那么 $a$ 中必须要有一个 $2$，否则无法区分 $2,3$。

既然必有一个 $2$，那么当 $i$ 为奇数时，$i$ 与 $i+1$ 是无法区分的，那么 $i$ 就必须被一个选了的数整除，这样才能体现出差别。

于是可以得出结论：选了的数一定是一段以 $2$ 开头的连续的质数。

考虑归纳证明：

当 $x > 2$ 时，$2$ 这个素数必选。

假设现在选了 $k$ 个质数，现在遇到了一个最小的 $i$，使它不能被这 $k$ 个质数整除，那么它也是一个质数，且是第 $k$ 个质数后最小的一个质数。

那么最后只需要判断它们在 $a$ 中是否出现即可。因为需要 $10^5$ 个素数，所以线性筛筛 $10^7$ 以内的素数就行了。

时间复杂度：$O(V+n\log n)$。

code:

```
#include<bits/stdc++.h>
#define in inline
#define re register
//#define int long long
using namespace std;
const int N=1e5+10,M=1e7+10;
map<int,int>mp;
int n,x,a[N],cnt;
int prm[M],vis[M],tot;
void prep(){
	for(int i=2;i<=M-10;i++){
		if(!vis[i])prm[++tot]=i;
		for(int j=1;j<=tot&&prm[j]*i<=M-10;j++){
			vis[i*prm[j]]=1;
			if(i%prm[j]==0)break;
		}
	}
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	prep();
	cin>>n>>x;
	if(x==2){
		cout<<0<<'\n';
		return 0;
	}
	for(int i=1;i<=n;i++){
		cin>>a[i];
		if(a[i]==1){
			cout<<1<<'\n';
			return 0;
		}
		mp[a[i]]=1;
	}
	if(!mp[2]){
		cout<<-1<<'\n';
		return 0;
	}
	cnt=1;
	for(;x>prm[cnt+1]&&mp[prm[cnt+1]];cnt++);
	if(x>prm[cnt+1])cout<<-1<<'\n';
	else cout<<cnt<<'\n';
	return 0;
}
```

---

### 题解 2：CF73E Morrowindows 题解

- 作者：Nodellaspkl（UID 636358）
- 发布时间：2026-08-24 16:34
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/s72xx5fl

## 题意简述

有一个秘密数字 $p$，且 $p\in[2,x]$。

Vasya 想要通过执行若干次询问，得知 $p$ 的值。其中，一次询问是指:

- 给定整数 $a$，得到 $\text{ceil}(\frac{x}{a})$ 的值。

在所有询问全部执行完毕前，Vasya **不会**得知询问的结果。

Vasya 有 $n$ 个可选的 $a_i$，求出得到 $p$ 的值的最小询问次数。如果执行全部询问后仍然无法得到结果，则输出 $-1$。

## 解法

::::success[观察 1]
首先如果 $a_i$ 中包含 $1$，那么显然一次询问就可以获得答案。
::::

::::success[观察 2]
在 $a_i$ 中不包含 $1$ 的前提下，如果我们不选择 $2$，那么一定存在一组 $p$ 和 $p + 1$ 我们不能区分。即 $a_i$ 中包含 $2$ 则选中 $2$，否则输出 $-1$。

证明：由于上述条件，可得所有可用的 $a_i$ 皆 $\geq 3$。所以，构造 $P=(\prod a_i)-1$，则易证选中任意的 $a_i$，$P$ 和 $P+1$ 操作的结果全部相等。
::::

::::success[结论]
根据上述结论，我们一定会选择 $2$，且可以将问题转化为对于任意一个 $p=2k+1(k\in \mathbb{Z})$，尝试区分 $p$ 和 $p + 1$。

我们发现对于上述所说的问题，能够区分 $p$ 和 $p + 1$ 的前提是存在一个 $a_i$，使得 $\text{ceil}(\frac{p}{a_i}) \neq \text{ceil}(\frac{p + 1}{a_i})$。

因为 $\text{ceil}(\frac{x}{a_i})$ 的值只有在 $x=ka_i\to ka_i + 1(k\in \mathbb Z)$ 时会改变，所以对于任意 $p\in [2, x]$，都存在一个选中的 $a_i | p$。

由于我们已经选中了 $2$，所以下一个应被选中的就是第一个不可被 $2$ 整除的数，即 $3$。

我们发现，这个实际上就是选择所有的质数 $prim_i\leq x$。

那么如果能选就是 $prim_i\leq x$ 的质数个数，不能选就输出 $-1$。

做完了。
::::

---

### 题解 3：CF73E题解

- 作者：黑部奈叶香（UID 714821）
- 发布时间：2022-12-27 19:12
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/34ow4ijq

$ x=2 $ 的时候答案显然为 $ 0 $。否则如果存在 $ a_i $ 为 $ 1 $ 则答案为 $ 1 $。

我们设 $ f(x,y) $ 表示 $ \lfloor \frac{x}{y} \rfloor $，则显然 $ y $ 固定的时候 $ f(x,y) $ 有单调性，则如果 $ a<b $，且 $ f(a,y)=f(b,y) $，则显然有 $ f(a,y)=f(a+1,y) $。
则显然 $ a $ 的选取必须满足从 $ 2 $ 到 $ x-1 $ 都至少存在一个 $ a_i $ 使得其能被整除。那么 $ a $ 显然应该包含 $ [2,x-1] $ 全部的素数，否则这个素数和它 $ +1 $ 的数不能被区分。反过来，用全部的素数显然根据上面的证明可以区分出所有数。

于是筛出所有素数之后判断是否至少出现一次即可。但观察到 $ x $ 很大，这样不能通过。

但是因为 $ x $ 以内的素数级别是 $ \frac{x}{\ln{x}} $ 级别的，打表可以发现 $ x > 2 \times 10^7 $ 的时候素数个数已经超过 $ n $，显然无解。于是筛到 $ 2 \times 10^7 $ 即可。

时间复杂度上面已经分析了，瓶颈在筛子的实现。

代码：

```cpp
#import <bits/stdc++.h>
using namespace std;
const int maxn=2e7+20;
int prime[maxn],a[maxn];
bool vis[maxn];
int tot=0;
void pre(int n) 
{
	for (int i=2;i<n;i++) 
	{
		if(!vis[i])
		    prime[tot++]=i;
		for (int j=0;j<tot;++j) 
		{
			if(i*prime[j]>n)
			    break;
			vis[i*prime[j]]=1;
			if(i%prime[j]==0)
			    break;
		}
	}
}
inline int read() 
{
	int x=0,f=1;
	char ch=getchar();
	while (ch<'0'||ch>'9') 
	{
		if (ch=='-') f=-1;
		ch=getchar();
	}
	while (ch>='0'&&ch<='9') 
	{
		x=x*10+ch-48;
		ch=getchar();
	}
	return x*f;
}
unordered_map<int,int>p;
signed main() 
{
	int n=read(),x=read();
	pre(2e7);
	if(x==2) 
	{
		puts("0");
		return 0;
	} 
	else 
	{
		for (int i=1;i<=n;i++)
		a[i]=read(),p[a[i]]++;
		if(p[1]) 
		{
			puts("1");
			return 0;
		} 
		else if(x>20*n) 
		{
			puts("-1");
			return 0;
		} 
		else 
		{
			bool ok=1;
			int ans=0;
			for (int i=0;i<tot;i++)
			if(prime[i]>=x)
			break; 
			else if(!p[prime[i]])
			ok=0; 
			else
			ans++;
			if(!ok)
			cout<<-1; 
			else
			cout<<ans;
		}
	}
}
```

---

