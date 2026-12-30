# AT_abc436_e [ABC436E] Minimum Swap

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc436_e

## 题目描述

给定一个整数序列 $P=(P_1,P_2,\ldots,P_N)$，它是 $(1,2,\ldots,N)$ 的一个排列。这里保证 $P$ 不等于 $(1,2,\ldots,N)$。

你希望执行以下操作零次或多次，使 $P$ 匹配序列 $(1,2,\ldots,N)$：

-   选择一对满足 $1\le i<j\le N$ 的整数 $(i,j)$，交换 $P_i$ 和 $P_j$ 的值。

设 $K$ 为使 $P$ 匹配序列 $(1,2,\ldots,N)$ 所需的最小操作数。

求在 $K$ 次操作中，**可以作为第一个操作**的操作数。两个操作被视为不同，当且仅当所选的整数对 $(i,j)$ 不同。

## 输入格式

第一行一个整数 $N$。


第二行 $N$ 个整数，表示 $P_1$ $P_2$ $\ldots$ $P_N$。

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
5
3 1 4 2 5
```

### 样例输出 #1

```text
6
```

### 样例输入 #2

```text
2
2 1
```

### 样例输出 #2

```text
1
```

### 样例输入 #3

```text
20
15 5 13 17 9 11 20 4 14 16 6 3 8 19 12 7 10 18 2 1
```

### 样例输出 #3

```text
77
```

## 提示

#### 样例解释 1

例如，目标可以在三步内实现：

-   选择 $(i,j)=(1,2)$。$P$ 变为 $(1,3,4,2,5)$。
-   选择 $(i,j)=(2,4)$。$P$ 变为 $(1,2,4,3,5)$。
-   选择 $(i,j)=(3,4)$。$P$ 变为 $(1,2,3,4,5)$。

目标不能在两步或更少步骤内实现，因此 $K=3$。

如上所述，选择 $(1,2)$ 作为第一步操作可以在三步内实现目标。此外，如果选择 $(1,3),(1,4),(2,3),(2,4),(3,4)$ 中的任意一个作为第一步操作，通过适当执行后续两步操作，可以使 $P$ 等于 $(1,2,3,4,5)$。

因此，输出 `6`。


#### 数据范围
### Constraints

-   $2\le N\le3\times10 ^ 5$
-   $1\le P _ i\le N\ (1\le i\le N)$
-   $P _ i\ne P _ j\ (1\le i\lt j\le N)$


- 所有输入值均为整数

## 题解（共 14 篇，已抓取 14 篇）

### 题解 1：Minimum Swap 题解

- 作者：skyx（UID 1228886）
- 发布时间：2025-12-13 21:53
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/t0bltki8

# Minimum Swap 题解

## 简要题意
这个题目很不说人话。

给你一个排列 $P$，最少需要 $K$ 次交换才能排好。在所有能用“最少交换次数”把排列 $P$ 排成有序的方案中，有多少种不同的“第一步交换 $(i,j)$”是合法的？保证 $P$ 不等于 $(1,2,\ldots,N)$。

## 题目分析

[oiwiki - 置换和排列](https://oi-wiki.org/math/permutation/)

排列 $P = (P_1, P_2, \dots, P_N)$ 本质上就是一个从位置到位置的映射，表示原来应该放数字 $i$ 的位置，现在放了数字 $P_i$。

我们考虑把这些把数写成若干个不相交的环（轮换表示），比如样例一：
```
5
3 1 4 2 5
```
就分成了 $(1,3,4,2), (5)$ 这两个环。

明显的是，在一个环里，**所有的数都放错了位置**，但只在这几个位置之间循环。不同环之间的数互不影响。

***

设这个置换分解成了 $c$ 个环。

考虑在一个环内，由于**所有的数都放错了位置**，所以每交换一次，环里就有一个位置被永久修正，而最后一个位置不需交换，于是：修正 $L$ 个位置，最少只需要 $L-1$ 次交换。

所以总最少交换次数：$\sum_{\text{每个环}}(L_k-1)=\left(\sum L_k\right)-c=N-c$

发现次数和环的个数有关，那么一次环内交换会怎样改变环的数量？

因为每交换一次，环里就有一个位置被永久修正，可以当作“分”出去了一个环，所以环数 $c' = c+1$。

于是做一次环内交换，总次数就会变小，于是如果能，在第一步（实际上是每一步）操作时，做环内交换是更优的。

于是答案就是：在一个环里的整数对 $(i,j)$ 的个数。

而每个环中能组成的合法对数有 $\dbinom{L}{2} = \dfrac{L\times (L - 1)}{2}$ 个，把所有环的结果加起来，就是最终答案。

## 代码实现
```cpp
#include <bits/stdc++.h>
using namespace std;
#define ll long long
#define db double
#define pii pair<int,int>
#define mp make_pair
#define fi first
#define se second
const int N=300006;
int p[N];
bool vis[N];
signed main()
{
	int sti=clock();

//	freopen(".in","r",stdin);
//	freopen(".out","w",stdout);
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	int n;
	cin>>n;
	for(int i=1; i<=n; i++)
	{
		cin>>p[i];
	}
	ll ans=0;

	for(int i=1; i<=n; i++)
	{
		if(vis[i]) continue; // 已经访问过的点跳过
		int cur=i;
		int sz=0; // 当前环的大小
		while(!vis[cur])
		{
			vis[cur]=1;      // 标记访问
			sz++;            // 环长度 +1
			cur=p[cur];      // 跳到下一个点
		}
		ans+=1ll*sz*(sz-1)/2; // 累加本环的点对数
	}

	cout<<ans<<endl;

//	cerr<<1.0*(clock()-sti)/CLOCKS_PER_SEC<<endl;
	return 0;
}

```

---

### 题解 2：AT_abc436_e 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2025-12-14 20:56
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/h7umc4bm

置换环。

![](https://cdn.luogu.com.cn/upload/image_hosting/9p5yu5cq.png)

![](https://cdn.luogu.com.cn/upload/image_hosting/gzw5n6h5.png)

![](https://cdn.luogu.com.cn/upload/image_hosting/2c5ftx6c.png)

注意到这是三个不同的 Q 群。

---

我们观察到这个 $p$ 数组是一个置换，构成了一个置换。

这个置换，我们考虑把它做一个图论的转化，对于每个 $i$ 连一条 $i \to p_i$ 的边。不难发现最终的图一定是由若干个环组成的（自环和二元环也算），这些环就叫做置换环。

然后你会发现，一个环只需要进行 $n-1$ 次交换就可以让它们全部满足排列的性质。

但是这些都不重要因为最后并没要求你求出这个 $k$。

嗯，然后我们继续来看原题问的，是说第一步有多少种操作方案。上结论，只要你选择的两个数处于同一置换环内，就是可以的！于是答案就是 $\sum len \times (len-1) \div 2$。但是为什么呢？

原因很简单，因为环里面的值都可以相互交换，都是没有问题的，因此直接看有多少组二元组就行了，注意是无序的喔！

```cpp
#include<bits/stdc++.h>
#define LL long long
#define UInt unsigned int
#define ULL unsigned long long
#define LD long double
#define pii pair<int,int>
#define pLL pair<LL,LL>
#define pDD pair<LD,LD>
#define fr first
#define se second
#define pb push_back
#define isr insert
using namespace std;
const int N = 3e5+5;
LL n,p[N],ans;bool vis[N];
LL read(){
    LL su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}

int main(){
    n=read();
    for(int i=1;i<=n;i++)p[i]=read();
    for(int i=1;i<=n;i++){
        if(p[i]==i||vis[i])continue;
        LL len=1,now=p[i];vis[p[i]]=1;
        while(now!=i)len++,now=p[now],vis[now]=1;
        ans+=len*(len-1)/2;
    }cout<<ans<<"\n";
    return 0;
}
```

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 3：ABC 436e 题解

- 作者：litjohn（UID 537934）
- 发布时间：2025-12-14 16:22
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/gki4rln0

首先 AC 代码：https://atcoder.jp/contests/abc436/submissions/71721931

时间看上去比较劣，大概是 IO 使用 read 太慢的缘故。

这篇题解就是为了这些私货而生的。

---
这个东西赛前恰好做过原题：CF1768D。套路非常类似。

具体而言考虑把排列视作一个置换：$i \to p_i$，分解为若干不同轨道。由于集合是有限的，所以每个轨道都是一个轮换。

根据函数图的经典结论，我们知道交换一个环上的两个点可以将环分裂，交换不同环的点会将两个环合并到一起。

我们的目标是将原始图变成一堆自环（消除掉所有尺寸大于 1 的环），这样我们发现，肯定在所有操作都是“有用的”的时候总操作次数最少。

也就是说，如果每次操作都将一个环分裂，这样操作次数最少。

那么我们的第一次操作可能是哪些呢？事实上你随便挑一个能够将环分裂的操作都行。

那么答案就随便求了：$\sum_{\text{for all cycles}} c(c-1)/2$，其中 $c$ 是轮换的大小。

---
然后回到那个结论。我们需要证明：交换同一个环上的两个不同点，环被分裂成两个。而交换不同环上的两个点，两个环合并。

考虑 $i, j$ 是同一个环上的两个点。设前驱分别为 $v_i, v_j$。交换 $i$ 和 $j$ 本质上相当于让 $v_i$ 指向 $j$ 而 $v_j$ 指向 $i$。

那么，就变成了 $v_i \to j \to p_j \to \dots$，注意到原本这也是一个环，也就是说那串省略号最后会绕回 $v_i$，这就成了一个环。而另一边同理，并且你会发现两个环没有交集。

对于 $i$ 与 $j$ 不在同一个环上的情形，那串省略号不再通向 $v_i$，而是通向 $v_j$，又从 $v_j$ 绕到 $i$，所以两个环就并成了一个。

---

### 题解 4：题解：AT_abc436_e [ABC436E] Minimum Swap

- 作者：shaotianyu（UID 781761）
- 发布时间：2025-12-16 21:07
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/h46izo1p

::::info[第一问]

给出一个非有序的排列，如何用最少的交换次数使其有序？

举个例子，我们给出一个排列 $p$：

| 位置  |  1 |   2|   3| 4  |  5 |  6 |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
|  **元素** |  **3** |  **2** |  **4** | **1**  | **6**  |   **5**|

对于元素 $i$，现在位于位置 $x$，他需要去到的是位置 $i$。我们可以用边来表示这样的关系，也就是将每一组位置 $x$ 和元素 $i$ 连边。对于这一组数据，结果为：
![](https://cdn.luogu.com.cn/upload/image_hosting/iubis0g7.png)

这个图告诉了我们什么信息？

位置 $1$ 上的元素要去位置 $3$，位置 $3$ 上的元素要去位置 $4$，位置 $4$ 上的元素要去位置 $1$。

位置 $5$ 上的元素要去位置 $6$，位置 $6$ 上的元素要去位置 $5$。

位置 $2$ 上的元素不需要动。

发现了什么吗？对于一个环 $C$，我们只需要进行 $|C|-1$ 次交换操作，就能完成对环内元素的排序。所有环排完序，整个排列就有序了。


::::


::::info[第二问]

我们按照上面的建图方法建图，即对于所有 $i$，建边 $(i,P_i)$。

第一次的交换操作，可以选择任意一个环中的任意两个元素进行交换，设建图后有 $m$ 个环（不含单点），于是答案就是：

$$
\sum_{i=1}^m {|C_i|\choose2}
$$


虽然意义上是有向图，但是由于题目性质，这里可以当无向图来建。使用并查集来维护。

时间复杂度 $O(n\alpha(n))$。
::::


::::success[代码]
```cpp
#include <bits/stdc++.h>
#define rep(i,a,b) for(int i=(a);i<=(b);i++)
using namespace std;
const int N=3e5+10;
int n,x,fa[N],siz[N];
long long ans; 
int find(int x){return (x^fa[x])?fa[x]=find(fa[x]):fa[x];}
void merge(int u,int v){
	int fu=find(u),fv=find(v);
	if(fu!=fv) fa[fu]=fv,siz[fv]+=siz[fu];
}
int main(){
	scanf("%d",&n);
	rep(i,1,n) fa[i]=i,siz[i]=1;
	rep(i,1,n) scanf("%d",&x),merge(x,i);
	rep(i,1,n) if(fa[i]==i) ans+=1ll*(siz[i]-1)*siz[i]/2ll;
	cout<<ans;
	return 0;
}
```
::::

---

### 题解 5：题解：AT_abc436_e [ABC436E] Minimum Swap

- 作者：_cccyfff_（UID 1311112）
- 发布时间：2025-12-16 13:43
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/2sgesm3f

### 题意简述
给定一个长度为 $n$ 的排列 $P$（排列是指 $1 \sim n$ 的每个数恰好出现一次），且 $P$ 不是升序的 $1,2,\dots,n$。我们可以执行操作：选择一对整数 $(i,j)$（$1 \le i < j \le n$），交换 $P_i$ 和 $P_j$ 的值。

设 $K$ 是将 $P$ 变为升序的最小操作次数，求有多少个不同的数对 $(i,j)$ 可以作为**第一个操作**，使得执行该操作后，剩余步骤能在 $K-1$ 次操作内完成（即总操作次数仍为 $K$）。
### 整体思路
对于排列 $P$，我们可以将其看作**位置的循环路径**：从位置 $i$ 出发，位置 $i$ 的数是 $P_i$，而数 $P_i$ 的正确位置是 $P_i$，因此我们可以走到位置 $P_i$；再从位置 $P_i$ 出发，走到位置 $P_{P_i}$，以此类推，最终会回到起点 $i$，形成一个**循环**。

**最小交换次数的推导**：长度为 $len$ 的循环需要 $len-1$ 次交换才能归位，设循环总数为 $cnt$，则最小交换次数 $K = n - cnt$（所有循环的长度和为 $n$）。

**合法数对的条件**：交换数对 $(i,j)$ 后，剩余操作次数需为 $K-1$，等价于**交换的两个位置属于同一个循环**（此时原循环拆分为两个，循环数 $cnt+1$，新的最小交换次数 $K' = n - (cnt+1) = K-1$，满足要求）；而长度为1的循环无法选出两个位置，因此仅需考虑 $len \ge 2$ 的循环。

找到每一个长度 $$len \ge 2$$ 的循环,计算组合数 $$\binom{len}{2} = \frac{len \times (len - 1)}{2}$$（即该循环内满足条件的数对），记录到最终答案中。
### Code
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
int n;
int p[300005]; // 存储排列 
bool vis[300005]; // 标记数组，标记位置是否被访问 
signed main(){
    cin.tie(nullptr)->sync_with_stdio(false);
    cin >> n;
    for(int i=1;i<=n;i++) cin >> p[i];
    int ans=0; // 存储最终答案 
    for(int i=1;i<=n;i++){
    	if(!vis[i]){ // 位置 i 未被访问，是新循环的起点 
    		int len=0; // 记录这个循环的长度 
    		int s=i; // 存储当前遍历位置 
    		while(!vis[s]){
    			vis[s]=1; // 标记为已访问 
    			s=p[s]; // 更新当前遍历到的位置 
    			len++; // 循环长度 + 1 
			}
			if(len>=2) ans+=(len*(len-1))/2; // 处理长度 >= 2的循环，累加合法数对数量 
		}
	}
	cout << ans << endl; // 输出答案 
    return 0;
}
```
[AC记录](https://atcoder.jp/contests/abc436/submissions/71754144)

---

### 题解 6：题解：AT_abc436_e [ABC436E] Minimum Swap

- 作者：Little_Cake_qwq（UID 1529169）
- 发布时间：2025-12-16 14:45
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/dobkbplf

upd on 2026.08.05：感觉之前写的太丑了，于是修改了一些地方。

切 e 了 qwq。

容易发现，若从 $i$ 向 $p_i$ 建边，其就会出现若干个环。

考虑一个性质，若第一步交换的两个下标在同一环，则这步成立。

:::info[证明]
对于一个环其有 $m$ 个节点，其最少需要 $m-1$ 步才能复原。而交换后，假设其会被分成两个分别包含 $a,b$ 个节点的环，就分别需要 $a-1$ 和 $b-1$ 步还原，就还要花 $a+b-2$ 步，也就是 $m-2$ 步，所以这步是有效的。  
:::

答案是好计算的：设第 $i$ 个连通块大小为 $c_i$，那么答案为 $\sum_i\dfrac{c_i(c_i+1)}{2}$。

:::success[AC code] 
```cpp
const int N=3e5+8;
int n,ans;
int son[N],vis[N];
signed main()
{
	n=read();
	for(int i=1;i<=n;i++) son[i]=read();
	for(int u=1;u<=n;u++)
		if(!vis[u]) {
			int cnt=1;
			for(int v=son[u];v!=u;v=son[v]) cnt++,vis[v]=1;
			ans+=(cnt-1)*cnt/2;
		}
	write(ans);
	return 0;
}
```
:::

---

### 题解 7：题解：AT_abc436_e [ABC436E] Minimum Swap

- 作者：Aux_sky（UID 1096250）
- 发布时间：2025-12-16 21:48
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/z8irol7j

赛时卡了 $20min$ 来写篇题解。

我们将 $i\rightarrow P_i$ 连一条有向边，由于 $P$ 是个排列，因此我们最终会连出若干个环，我们的目标就是让所有 $P_i=i$ 也就是只存在自环。

每次操作相当于使 $i\rightarrow P_j$ 并使 $j\rightarrow P_i$。

考虑在这种情况下每次操作会带来什么贡献。

1. 若操作的 $P_i,P_j$ 在同一环内，则我们发现这次操作会把这个环拆成两个环，造成了 $1$ 的贡献。
2. 若操作的 $P_i,P_j$ 不在同一环内，则本次操作会合并两个环，造成 $-1$ 的贡献。

我们显然希望环的数量最多，因此只有 1 类操作是有价值的，因此我们相当于统计不同的 1 类操作的个数。

那么就很好计数了，任意环内的任意点对均为合法操作，因此我们设 $sz_i$ 为环 $i$ 的大小，答案即为：

$\displaystyle \sum \frac{sz_i\times(sz_i-1)}{2}$

简单用并查集维护连通块即可。

::::success[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define ull unsigned ll
const int N=3e5+5;
int p[N],n,cnt,sum,id[N],f[N],sz[N];
ll ans;
int gf(int x){return f[x]==x?x:f[x]=gf(f[x]);}
void hb(int x,int y){
	if(gf(x)==gf(y))return;
	sz[gf(y)]+=sz[gf(x)];
	f[gf(x)]=gf(y);
}
int main(){
	scanf("%d",&n);
	for(int i=1;i<=n;++i)
		scanf("%d",&p[i]),id[p[i]]=i,sz[i]=1,f[i]=i;
	for(int i=1;i<=n;++i){
		if(p[i]==i)continue;
		hb(p[i],i);
	}
	for(int i=1;i<=n;++i)
		if(f[i]==i)ans+=1ll*sz[i]*(sz[i]-1)/2;
	printf("%lld",ans);
	return 0;
}
```
::::

---

### 题解 8：题解：AT_abc436_e [ABC436E] Minimum Swap

- 作者：Expert_Dream（UID 768530）
- 发布时间：2025-12-16 23:31
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/91lahiqk

[CSDN广告](https://blog.csdn.net/weixin_73489612/article/details/155879081?sharetype=blogdetail&sharerId=155879081&sharerefer=PC&sharesource=weixin_73489612&spm=1011.2480.3001.8118)。

> 给你一个排列 $p$，操作是进行若干次选择 $x$ 和 $y$，并交换 $p_x$ 和 $p_y$，使得 $p$ 变得有序。问能够使得在最优次数下的交换第一步操作的方案数。

对于交换排列一类的题目有个套路。建图，通过 $p_i$ 向 $i$ 连边。表示从 $p_i$ 要移动到 $i$。

而最优解如何求呢？我们发现对于这个构建的有向图中，若出现一个环的大小为 $k$，则使这个环变为有序需要 $k-1$ 步。

显然，环与环之间的贡献是独立的，不同的环之间不会有影响（如果还有影响关系，那么就会并到一个环中）。因此，跨越环做操作肯定是不优的。

所以说对于每一个操作。相当于从环中间拿走了一个点（也就是说匹配成功了，$p_i = i$）。那么最少操作便是 $k-1$。

那么对于这道题，由于只有第一步操作，我们对于每一个大小为 $k$ 的环，累计选两个点的方案数 $\dbinom{k}{2}$。

---

### 题解 9：AT_abc436_e

- 作者：TP2010（UID 1636468）
- 发布时间：2025-12-14 09:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/hlx8j8zq

## 前言

一道清新的小计数题。

### 分析

考虑从每个元素向其最终位置连边。

由于每个元素会有一条出边和一条入边，所以会形成若干个环。

:::info[比如这样]{open}

![](https://cdn.luogu.com.cn/upload/image_hosting/9003bpuz.png)

:::

最终状态为每个元素都有一个自环。

考虑如何从中间状态向最终状态转移：

1. 如果交换某两个环内的元素，则会合并两个环。

:::info[交换 2 6]

![](https://cdn.luogu.com.cn/upload/image_hosting/i4xn81i9.png)

:::

2. 如果交换同一个环内的两个元素，则会分裂出两个环。

:::info[交换 1 4]

![](https://cdn.luogu.com.cn/upload/image_hosting/09epctwu.png)

:::

由于最终是要使环的数量等于点数，所以2操作是有利的，那么第一步合并同一个环的元素才行。

答案统计：遍历每一个环，记环的大小为 $sz_i$ ,则 $ans=\sum C_{sz_i}^{2}$。

时间复杂度 $O(n)$。

空间复杂度 $O(n)$。

:::info[Code]

```
#include <bits/stdc++.h>
using namespace std;

inline int read(){
    int d=0,f=0;char ch=getchar();
    while (!isdigit(ch)) f|=(ch=='-'),ch=getchar();
    while (isdigit(ch)) d=d*10+ch-'0',ch=getchar();
    return f?-d:d;
}

const int N=300005;
int n,p[N],cnt;
long long ans=0;
bool st[N];
void dfs(int u){
    cnt++;st[u]=1;
    if (!st[p[u]]) dfs(p[u]);
}
int main(){
    n=read();
    for (int i=1;i<=n;i++) p[i]=read();
    for (int i=1;i<=n;i++)
        if (!st[i]){
            cnt=0,dfs(i);
            ans+=1ll*cnt*(cnt-1)/2;
        }
    printf("%lld\n",ans);
    return 0;
}
```
:::

求赞 QwQ

---

### 题解 10：题解：AT_abc436_e [ABC436E] Minimum Swap

- 作者：AnotherDream（UID 1208546）
- 发布时间：2025-12-16 16:21
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/cpsh11so

## 题意简述
一个排列，每次交换两个元素使排列有序。问你有多少种**第一次**交换元素的方法，使总交换数最小。
## 思路
可以考虑从 $i$ 到 $P_i$ 连边，因为有 $n$ 个点和 $n$ 条边，而且每个点的出度为 $1$，所以它一定由若干的环构成。  
对于每个环，如果环的大小为 $k$，那么最少需要 $k-1$ 次交换可以让环内有序。

如果我们交换环内的两个元素，它会劈成两个环，大小分别为 $x$ 和 $y$，环内的总交换数是 $(x-1)+(y-1)+1$，因为 $x+y=k$，所以总的操作数不变。  
但是我们交换不在同一环内的元素，则是合并两个环，根据上述的分析方法，操作数会多 $2$。

所以我们处理每一个环，环的大小为 $k$，那么交换这个环内元素的方案是 $\frac{k(k-1)}{2}$。
## 代码
``` cpp
#include <bits/stdc++.h>
using namespace std;
#define fir first
#define sec second
#define debug cerr<<"The code runs successfully.\n";
#define endl '\n'
#define TRACE 1
#define tcout TRACE && cout
#define fst ios::sync_with_stdio(false); cin.tie(0); cout.tie(0);
#define int long long
const int P = 998244353; 
const int Base = 33331;
#ifdef int
const int INF = 0x3f3f3f3f3f3f3f3f;
#else
const int INF = 0x3f3f3f3f;
#endif
const int N = 3e5 + 10, M = 1e6 + 10;
int a[N],vis[N],n,ans;
signed main() {
	fst;
	cin>>n;
	for(int i=1;i<=n;i++) {
		cin>>a[i];//a[i]代表的其实就是这个点的出边
	}
	for(int i=1;i<=n;i++) {
		if(!vis[i]) {//没有被访问的新的环
			int ccf=0,cnt=i;//ccf环的大小 cnt当前的点
			while(1) {
				ccf++;
				vis[cnt]=1;
				if(a[cnt]==i) break;//环到了尽头
				cnt=a[cnt];
			}
			ans+=ccf*(ccf-1)/2;//处理答案
		}
	}
	cout<<ans<<endl;
	return 0;
}
```

---

### 题解 11：题解：AT_abc436_e [ABC436E] Minimum Swap

- 作者：Camellia2025（UID 1039923）
- 发布时间：2025-12-16 13:02
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xh8oeej3

## solution

首先观察样例，发现如果一个数就在它原本的位置上，那么换掉一定不优。

那么如果是两个数互相在对方的位置上呢，那么一定是交换这两个位置最优。

进一步想想，如果某个位置的数为 $x$，那么我们就从这个位置跳到 $p_x$，上，这样最终一定会形成一个环，那么整个序列就会分成若干个环。

如果是两个不同环间的数进行交换，那么显然会合并成一个大环，反之，如果是同一个环内的数交换，就会分裂成两个小环。而最终情况就是每个点单独成环。

于是想要达成最小次数，第一步一定是在任意环内两数的交换，直接计数即可。

## code

```
#include <bits/stdc++.h>

#define int long long

using namespace std;

const int N = 3e5 + 10;

int n, cnt, ans, a[N];

bool vis[N];

void dfs (int x) {
	vis[x] = 1, ++ cnt;
	if (!vis[a[x]]) dfs (a[x]);
}

signed main () {
	ios :: sync_with_stdio (false), cin.tie (0), cout.tie (0);
	
	cin >> n;
	for (int i = 1; i <= n; ++ i)
		cin >> a[i];
	
	for (int i = 1; i <= n; ++ i)
		if (!vis[i]) cnt = 0, dfs (i), ans += cnt * (cnt - 1) / 2;
	
	cout << ans << endl;
	
	return 0;
} 
```

---

### 题解 12：题解：AT_abc436_e [ABC436E] Minimum Swap

- 作者：__O_v_O__（UID 752549）
- 发布时间：2025-12-16 09:28
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/6f5yfwpk

首先考虑我们要怎么操作才能使次数最少。

容易发现，每一次操作一定至少会减少一个位置不对的数。但是减少操作次数的情况发生在，当交换某两个数时，它们都正好到了正确的位置上，此时减少了两个位置不对的数。

考虑这种情况会如何发生：当一些数和它们应该放的位置连边形成环（如 $1$ 到 $2$，$2$ 到 $3$，$3$ 到 $1$）时，此时就能节省一次操作次数。要使总操作次数最少，那么就只能交换环内的元素，不能交换环外的元素。

那么答案就很好统计了，并查集处理出所有环，对于一个大小 $x$ 的环，它的方案数为 $\frac{x(x-1)}{2}$。把每个环的方案数相加就是最终答案。

**AC code:**

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int n,a[600001],fa[600001],si[600001],vi[600001],an;
int fi(int x){
	return (x==fa[x]?x:fa[x]=fi(fa[x]));
}
void un(int x,int y){
	x=fi(x),y=fi(y);
	if(x==y)return;
	fa[x]=y,si[y]+=si[x];
}
signed main(){
	ios::sync_with_stdio(0);
	cin>>n;
	for(int i=1;i<=n;i++)fa[i]=i,si[i]=1;
	for(int i=1;i<=n;i++){
		int x;cin>>x;
		un(x,i);
	}
	for(int i=1;i<=n;i++){
		int no=fi(i);
		if(vi[no])continue;
		vi[no]=1;
		an+=si[no]*(si[no]-1)/2;
	}
	cout<<an;
	return 0;
}
```

---

### 题解 13：题解：AT_abc436_e [ABC436E] Minimum Swap

- 作者：Nake_fu（UID 727172）
- 发布时间：2025-12-16 18:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/q2izrmjs

这是一道带一点思考的题目，题意也很好理解，就不在赘述。

## 思路

对于任意一个数来说，我们贪心的把它放到应放的位置，此时操作次数最多是 $1$。

同理对于多个不在应在的位置上的数来说，对于每一个数，我们贪心的把它放到其对应的位置，并且在循环的过程中总会有尽头，因为总会有一个数放在它应放的位置上了，这就是一种环的结构。

那么对于环来说，同一个环其中的任意一条边先开始都没有问题，但是在不同的环中，就不能跨越执行不同环中的操作，因此我们只能对同一个环进行计数操作。

我们只需要找出不同的环，把其中的数修改在应放的位置上，再进行简单计数即可。

# [ACcode](https://atcoder.jp/contests/abc436/submissions/71698923)
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
ll n;
ll a[2000010];
bool vis[2000010];
ll ans;
signed main()
{
    cin>>n;
    for(ll i=1;i<=n;i++) cin>>a[i];
    for(ll i=1;i<=n;i++)
    {
        if(!vis[i])
        {
            ll cnt=0;
            ll j=i;
            while(j>=1 && j<=n && !vis[j])
            {
                vis[j]=1;
                j=a[j];
                cnt++;
            }
            ans+=cnt*(cnt-1)/2;
        }
    }
    cout<<ans;
    return 0;
}
```

---

### 题解 14：题解：AT_abc436_e [ABC436E] Minimum Swap

- 作者：wcmz（UID 1903831）
- 发布时间：2025-12-16 17:14
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ipbrq345

# AT_abc436_E 题解
## 题意：
有一个序列 $P=\left ( P_{1},P_{2}\dots , P_{N}\right ) $，他是 $\left ( 1,2\dots, N\right )$ 的一种排列。每一次操作可以选择两个下标 $i$ 和 $j$，将 $p_{i}$ 与 $p_{j}$ 交换。设一个整数 $K$ 为可以使这个排列有序的交换次数，问有多少种第一次操作的可能，使得总操作次数仍为 $K$。
## 思路：
考虑一个排列：
```cpp
6
3 2 1 4 6 5
```
我们将他分为下面几个环：
```cpp
3 2 1
4
6 5
```
可以发现，每个环中的数都放错了位置。下面我们考虑，如何交换为最优：当一个环内两个位置 $p_{i}$ 与 $p_{j}$ 都在正确的位置时，交换他们显然不优。当两个位置 $p_{i}$ 与 $p_{j}$ 交换后都处在对的位置，显然最优。当我们做完一次交换时，相当于是分出去了一个环。所以我们只用求出环内 $\left ( i,j \right )$ 的所有数量，把所有的结果加起来，输出即可。
# 代码：
```cpp
#include<bits/stdc++.h>
#define N 300005
typedef long long ll;
using namespace std;
ll n,ans,P[N],vst[N];
int main(){
	cin>>n;
	for(ll i=1;i<=n;i++) cin>>P[i];
	for(ll i=1,c,x;i<=n;i++) if(!vst[i]){
		c=0,x=i;
		while(!vst[x]){ vst[x]=1,x=P[x],c++; }
		ans+=c*(c-1)/2;
	}
	cout<<ans;
    return 0;
}
```

---

