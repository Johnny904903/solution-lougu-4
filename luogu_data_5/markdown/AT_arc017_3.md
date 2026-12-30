# AT_arc017_3 [ARC017C] 無駄なものが嫌いな人

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc017_3

## 题目描述

我讨厌无用的东西，所以只说我想说的，不说废话。
世上有一种叫做“背包问题”的东西，就是考虑如何把物品装进一个固定大小的背包，使得价值尽可能高，但我觉得考虑这些都是无用的。
即使价值再高，如果背包里出现了多余的空间，我也无法容忍。我讨厌无用的东西。
现在，这里有一个大小为 $X$ 的背包和 $N$ 个物品。
第 $i$ 个物品的大小为 $w_i$。至于物品的价值，考虑也没用，所以忽略不计。
有多少种方法可以装物品，使得背包里没有多余的空间呢？
也就是说，从 $N$ 个物品中选出若干个，使得它们的大小之和恰好等于 $X$，有多少种选法？
我一开始想用手算这个问题，但发现这是一种无用的手段，所以决定拜托你来做。
请写一个没有无用计算时间的程序来解决这个问题，帮我节省无用的时间。

输入通过标准输入按以下格式给出。

> $N$ $X$  
> $w_1$  
> $w_2$  
> $\vdots$  
> $w_N$

- 第 1 行给出表示物品个数的整数 $N\ (1\leq N\leq 32)$ 和表示背包大小的整数 $X\ (1\leq X\leq 10^9)$，两者以半角空格分隔。
- 第 2 行到第 $N$ 行，每行给出一个物品的大小。第 $i$ 行为第 $i$ 个物品的大小 $w_i\ (1\leq w_i\leq 5\times 10^7)$。

请输出一个整数，表示从 $N$ 个物品中选出若干个，使得它们的大小之和恰好等于 $X$ 的选法数。

例如：

```
5 5
1
1
2
3
4
```

输出：

```
4
```

无多余空间的选法有以下 $4$ 种：
- 选择物品 $1$、物品 $2$、物品 $4$：$1+1+3=5$
- 选择物品 $1$、物品 $5$：$1+4=5$
- 选择物品 $2$、物品 $5$：$1+4=5$
- 选择物品 $3$、物品 $4$：$2+3=5$

注意，物品 $1$ 和物品 $2$ 虽然重量相同，但视为不同的物品。

```
8 21
10
4
2
30
22
20
8
14
```

输出：

```
0
```

无论如何选择物品，都无法使大小之和恰好为 $21$。

```
20 100000000
35576749
38866484
6624951
39706038
11133516
25490903
14701702
17888322
14423251
32111678
24509097
43375049
35298298
21158709
30489274
37977301
19510726
28841291
10293962
12022699
```

输出：

```
45
```

```
16 8
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
```

输出：

```
12870
```

## 输入格式

第 1 行：两个整数 $N$ 和 $X$，以空格分隔。
第 2 行到第 $N+1$ 行：每行一个整数 $w_i$，表示第 $i$ 个物品的大小。

## 输出格式

输出一个整数，表示选出若干个物品，使得它们的大小之和恰好等于 $X$ 的选法数。

## 提示

- 物品的个数 $N$ 不超过 $32$，可以考虑使用“折半枚举”或“meet-in-the-middle”算法。
- 物品的大小和背包容量都可能很大，不能用常规的动态规划。
- 物品可以不选，也可以全部选，选法数包括所有可能的子集。
- 物品即使大小相同，也视为不同的物品。

由 ChatGPT 4.1 翻译

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：题解：AT_arc017_3 [ARC017C] 無駄なものが嫌いな人

- 作者：zap2727（UID 1360815）
- 发布时间：2026-06-06 20:09
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/kqfyjlbo

这是一道折半搜索的模板题。
# 朴素骗分做法
空间不够，显然爆搜，$O(2^n)$。
# 折半搜索
顾名思义，就是把序列“砍断”，两半分别爆搜。我们发现 $N$ 的一半是 $16$，是可以爆搜的！

我们先考虑后半段。设搜出来的和为 $s$。那剩下前半段就是 $X-s$。然后对于前半段用 map 记录每个和的出现次数，后半段直接拿来用。正确性类比乘法原理。  

看不懂的可以结合代码。剪枝自己剪。

# AC CODE
:::success[代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
int N,H,x,w[35];
map<int,int> cnt;
long long ans;
void dfs1(int i,int s){
    if(s>x)return;
    if(i>H){
        cnt[s]++;return;
    }
    dfs1(i+1,s);dfs1(i+1,s+w[i]);
}
void dfs2(int i,int s){
    if(s>x)return;
    if(i>N){
        ans+=cnt[x-s];return;
    }
    dfs2(i+1,s);dfs2(i+1,s+w[i]);
}
int main(){
    cin>>N>>x;H=N>>1;for(int i=1;i<=N;i++)cin>>w[i];
    dfs1(1,0);dfs2(H+1,0);
    cout<<ans<<endl;
    return 0;
}
```
:::
[记录](https://atcoder.jp/contests/arc017/submissions/76421514 "zap2727的AC提交记录")

:::info[后话]
update: 修复了骗分做法的错误复杂度分析：应该是 $O(2^n)$ 而不是 $O(n^2)$。请管理员大大通过一下谢谢。

微调了一下格式，新增了一个换行。
:::

---

### 题解 2：AT809 無駄なものが嫌いな人

- 作者：Dr_Gilbert（UID 574568）
- 发布时间：2022-06-03 17:01
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/3nx6wnhd

# AT809 無駄なものが嫌いな人

【题目大意】

一个容量为 $X$ 的背包，有 $N$ 个物品，每个物品有其体积 $w_i$，求恰好装满背包的方案数。

- $N\le32$，$w_i\le5\times10^7$，$X\le10^9$。

看到 $X\le10^9$ 的数据范围，发现本题一定不是普通的 DP。但注意到 $N$ 的数据范围为 $N\le32$，假如你学过双向搜索，应该可以想到用双向搜索解决这个问题。

双向搜索一般用于数据范围较小的题目，并且一般要求的答案是在“全部”的前提下计算的，同时最终的答案可以通过两部分答案进行累加计算。例如本题要求恰好把背包装满，且装满的方案可以通过一些没有恰好装满的方案相加得到，所以本题考虑双向搜索。

双向搜索一般将搜索折半，先搜前一半，并且将各状态存到一个 `map` 里。接下来搜后一半，后一半搜完后用“全部”减去状态，尝试将前一半和后一半进行拼接。具体可以参考以下代码实现：

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
int n,tot,val[40],ans;
unordered_map<int,int> mp;
void dfs1(int x, int v){
	if (x>n/2){
		mp[v]++;return;
	}
	dfs1(x+1,v+val[x]);
	dfs1(x+1,v);return;
}
void dfs2(int x, int v){
	if (x>n){
		int tmp=tot-v;
		ans+=mp[tmp];return;
	}
	dfs2(x+1,v+val[x]);
	dfs2(x+1,v);return;
}
signed main(){
	cin>>n>>tot;
	for (int i=1;i<=n;i++) cin>>val[i];
	dfs1(1,0);dfs2(n/2+1,0);
	cout<<ans<<endl;return 0;
}
```

同时，双向搜索也有其他几道比较简单的例题，如[[CEOI2015 Day2]世界冰球锦标赛](https://www.luogu.com.cn/problem/P4799)，[[USACO09NOV]Lights G](https://www.luogu.com.cn/problem/P2962)。

---

### 题解 3：题解 AT809 【無駄なものが嫌いな人】

- 作者：MY（一名蒟蒻）（UID 240191）
- 发布时间：2021-01-01 16:25
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/kinq2mpo

这里介绍两种折半搜索写法。

首先这题直接爆搜一定会炸。~~如果您没有搜炸大概率也不会看题解。~~

那么考虑折半搜索~~五五开~~。

## 思路一 map
好像已经有大佬讲过这种做法了。

将搜索区间五五开之后处理出一半结果，另一半搜索出结果`v`时直接将上一半`X-v`的数量统计进答案。
### Code
```cpp
int n,x,w[50];
int ans;
map <int,int> m;

void dfs(int sum,int l,int r,bool f)
{
	if(sum > x) return ;
	if(l > r)
	{
		if(f) m[sum]++;
		else ans+=m[x-sum];
		return ;
	}
	dfs(sum+w[l],l+1,r,f);
	dfs(sum,l+1,r,f);
	return ;
}

int main()
{
//	freopen("work.in","r",stdin);freopen("work.out","w",stdout);
	scanf("%d%d",&n,&x);
	for(int i=1;i<=n;i++)
		scanf("%d",&w[i]);
	int mid=(1+n) >> 1;
	dfs(0,1,mid,true);
	dfs(0,mid+1,n,false);
	printf("%d\n",ans);
//	fclose(stdin);fclose(stdout);
	return 0;
}
```
时间447ms，空间9.43MB。
## 思路二 vector
`vector`的想法是处理一半结果存进去并二分。

但是题目要求刚好装满

所以要判等

注意**能判断**的条件是有一个`a[i] >= x-b[i]` 

然后用`upper_bound`出来的下标减掉`lower_bound`的下标计入答案

`upper_bound`和`lower_bound`找不到答案没有影响，读者可以思考一下为什么。

常数小空间少，性能完胜map，但是代码复杂度高一些，不过问题不大。

时间280ms，空间3.86MB
### Code
```cpp
int n,x,w[50],ans;
vector <int> a,b;

void dfs(int sum,int l,int r,vector <int> &v)
{
	if(sum > x) return ;
	if(l > r) {v.push_back(sum); return ;}
	dfs(sum+w[l],l+1,r,v);
	dfs(sum,l+1,r,v);
	return ;
}

int main()
{
//	freopen("work.in","r",stdin);freopen("work.out","w",stdout);
	scanf("%d%d",&n,&x);
	for(int i=1;i<=n;i++)
		scanf("%d",&w[i]);
	int mid=(1+n) >> 1;
	dfs(0,1,mid,a); dfs(0,mid+1,n,b);
	sort(a.begin(),a.end());
	for(int i=0,t;i<(int)b.size();i++)
	{
		t=lower_bound(a.begin(),a.end(),x-b[i])-a.begin();
		if(t < (int)a.size() && a[t] == x-b[i])
			ans+=upper_bound(a.begin(),a.end(),x-b[i])-a.begin()-t;
	}
	printf("%d\n",ans);
//	fclose(stdin);fclose(stdout);
	return 0;
}
```
**AT题库记得行末输出换行。**
## Thank you for your reading!
点个赞再走嘛QwQ

---

### 题解 4：题解：AT_arc017_3 [ARC017C] 無駄なものが嫌いな人

- 作者：starowo（UID 1253524）
- 发布时间：2025-07-29 22:08
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/62izp7fl

## 思路

~~一看就是背包裸题~~

注意到本题数据范围 $1\le X\le 10^9$，所以我们肯定不能用暴搜，考虑[折半搜索](https://oi-wiki.org/search/bidirectional/)。我们可以先枚举前 $\frac{n}{2}$ 个物体所占体积的情况，再去枚举剩下物体所占体积的情况，统计体积和恰好为 $X$ 的情况。

这样我们可以把前半段搜出的结果存到 map 中，最后将后半段搜索结果恰好装满的情况累加，这个题就做完了。

## code
```cpp
#include<bits/stdc++.h>
using namespace std;
int n,x,ans,t,a[114],k;
map<int,int> m;
int main(){
	cin>>n>>x;
	k=n/2;
	for(int i=0;i<n;i++) cin>>a[i];
	for(int i=0;i<(1<<k);i++){  //前半段
		t=0;
		for(int j=0;j<k;j++)
			if(1&(i>>j))
				t+=a[j];  
		m[t]++; 
	}
	for(int i=0;i<(1<<(n-k));i++){ //后半段
		t=0;
		for(int j=0;j<n-k;j++) 
			if(1&(i>>j))
				t+=a[j+k];  
		if(t<=x) ans+=m[x-t]; //统计
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 5：题解 AT809 【無駄なものが嫌いな人】

- 作者：shenmadongdong（UID 71491）
- 发布时间：2020-12-09 19:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1rptpjoy

折半搜索裸题。

暴力枚举前 $\left\lfloor\dfrac{n}{2}\right\rfloor$ 个物品所占体积种类，再暴力枚举剩下物品所占体积求出答案

具体的，将前半段暴枚出的体积存到 map 里，然后如果后半段暴枚出 $m$ 体积，把答案加上 map 里 $X-m$ 的值即可

代码大概是这样的：
```cpp
map<int,int> mp;
int w[33],n,x,ans;
int main()
{
	cin>>n>>x;
	for(int i=1;i<=n;i++) w[i]=read();
	for(int j=0;j<(1<<n/2);j++)
    {
		int s=0;
		for(int i=1;i<=n/2;i++) if (j>>i-1&1)s+=w[i];
		mp[s]++;
	}
	for(int j=0;j<(1<<n-n/2);j++)
    {
		int s=0;
		for(int i=n/2+1;i<=n;i++) if (j>>i-n/2-1&1) s+=w[i];
		ans+=mp[x-s];
	}
	cout<<ans<<'\n';
	return 0;
}
```

---

