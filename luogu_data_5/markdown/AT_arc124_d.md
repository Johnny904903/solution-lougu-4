# AT_arc124_d [ARC124D] Yet Another Sorting Problem

- 难度：提高+/省选−（difficulty=5）
- 标签：贪心, 并查集, 图论建模, Ad-hoc
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc124_d

## 题目描述

给定一个由 $1,2,\ldots,N+M$ 这 $N+M$ 个整数组成的排列 $p$，其长度为 $N+M$，第 $i$ 个数为 $p_i$。

你可以进行如下的**操作**，次数不限：

操作：选择一个 $1 \leq n \leq N$ 的整数 $n$ 和一个 $1 \leq m \leq M$ 的整数 $m$，交换 $p_n$ 和 $p_{N+m}$。

请你求出将 $p$ 排成升序所需的最小操作次数。在本题的约束下，可以证明一定能够将 $p$ 排成升序。

## 输入格式

输入以如下格式从标准输入给出。

> $N$ $M$ $p_1$ $\cdots$ $p_{N+M}$

## 输出格式

输出将 $p$ 排成升序所需的最小操作次数。

## 样例

### 样例输入 #1

```text
2 3
1 4 2 5 3
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
5 7
9 7 12 6 1 11 2 10 3 8 4 5
```

### 样例输出 #2

```text
10
```

## 提示

## 限制条件

- 所有输入均为整数。
- $1 \leq N, M \leq 10^5$
- $1 \leq p_i \leq N+M$
- $p$ 是 $1,2,\ldots,N+M$ 的一个排列。

由 ChatGPT 4.1 翻译

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：[ARC124D] Yet Another Sorting Problem

- 作者：Tx_Lcy（UID 253608）
- 发布时间：2022-11-23 14:57
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/w6wiuws6

本篇题解是对 @Missa 大佬题解的一些浅显易懂的解读与补充。

我们定义前 $n$ 个点为白点，后 $m$ 个点为黑点。

首先要对这些点连边，我们从 $i$ 向 $p_i$ 连一条边，那么我们最终的要求就是整个图所有点都变成孤立点。

画一画图，发现，我们对两个数 $x,y$ 进行操作等价于交换 $x$ 和 $y$ 连向的那个点，再画一画图，发现一个规律：若 $x,y$ 当前不在一个环内，则 $x$ 和 $y$ 被并到了一个环中，否则原来的环在 $x,y$ 两个点被断开，分裂成两个独立的弧。

如果两个异色点 $x$ 与 $y$，且 $p_x=y$，则我们操作 $x,y$，可以使 $p_x=p_y,p_y=p_x=y$，发现 $y$ 变成了一个孤立点，我们成功把 $y$ 分裂出来了。如果此环是非纯色的，则我们一定能找到两个点 $x,y$ 满足以上条件。每次减少一个颜色多于另一色的颜色，就能保证可以把所有点分开。

那么，只要把所有纯色环合并，就能通过 $n+m-cnt$ 次操作分开所有点，其中 $cnt$ 表示环的数量。

贪心地想，环数越多越好。同时，把一对纯异色环合并起来，一次操作能减少两个纯色环，也是很贪心的选择。

剩下的部分参见 [Missa 大佬的博客](https://www.luogu.com.cn/blog/purplevine/solution-arc124d)，我认为他讲的很清楚了。

---

### 题解 2：arc124D Yet Another Sorting Problem 题解

- 作者：Missa（UID 443664）
- 发布时间：2022-11-19 13:06
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/a13j9876

题意：给定长度为 $n+m$ 的排列 $p$，其中 $1-n$ 位置为白色，$n+1-n+m$ 位置为黑色，每次交换一个白色位置与一个黑色位置的数，求把 $p$ 变成升序的最少操作次数。

[link to atcoder](https://atcoder.jp/contests/arc124/tasks/arc124_d) | [link to Luogu](https://www.luogu.com.cn/problem/AT_arc124_d)

看到排列，首先想建图。看到变成升序，想到了 thupc2022 那道造计算机，不过那题钦定了 $m=2$。

连边 $i \to p_i$，则一次操作交换两个异色点的指向。容易发现如果二者不在一个环中，则合并至一个环；否则，原环分裂成两个。容易发现总可以把一个环上连续一段“弧”分裂出来，要求两端弧的左端点异色。

如果 $x$ 指向异色点 $y$，对 $x,y$ 做一次操作，$y$ 就会脱离环。非纯色环一定能找到这样的点，每次减少一个颜色多于另一色的颜色，就能保证可以把所有点分开。

那么，只要把所有纯色环合并，就能通过 $n+m-cnt_{\text{环数}}$ 次操作分开所有点。

让环数多一些是好的；同时，把一对纯异色环合并起来，一次操作能减少两个纯色环，也是很贪心的选择。

设原来有 $k$ 个连通块，$a$ 个大小超过 $1$ 的纯白环，$b$ 个大小超过 $1$ 的纯黑环，则开始的合并耗费 $\max\{a,b\}$ 次操作，剩余 $k-\max\{a,b\}$ 个环，最后一步操作 $n+m-(k - \min\{a,b\})$ 次，总共 $n+m-k+2\max\{a,b\}$ 次操作。

还有一些一遍合并一遍分裂的可能最优解，这些等效到先合并再分裂，而由上面的构造能看出这是先合并再分裂时的最优解。

官方题解证明了进行 $i$ 次操作后 $f(i) = i + n + m - k_i + 2 \max\{a_i,b_i\} \geq f(i-1)$，带下标的数字意为操作 $i$ 次后的值。

感觉“先合并再分裂”这里还是比较自然的，最大化连通块的想法也属自然，但是对最优解的证明略繁琐。

```cpp
#include <cstdio>
#include <iostream>
using namespace std;
const int M = 3e5 + 5;
int n, m, p[M], k, a, b; bool col[M], vis[M];
int main(){
    scanf("%d %d", &n, &m);
    for(int i = 1; i <= n+m; i++) scanf("%d", &p[i]);
    for(int i = 1; i <= n; i++) col[i] = 1;
    for(int i = 1; i <= n+m; i++) {
        if(vis[i]) continue;
        int j = i, len = 0, cnt = 0;
        do {
            cnt += col[j]; ++len;
            vis[j] = 1; j = p[j]; 
        } while(j != i);
        ++k;
        if(cnt == 0 && len > 1) ++a;
        else if(cnt == len && len > 1) ++b;
    }
    printf("%d\n", n + m - k + 2*max(a, b));
}
```

---

### 题解 3：题解：AT_arc124_d [ARC124D] Yet Another Sorting Problem

- 作者：zhengpie（UID 677078）
- 发布时间：2026-05-14 15:43
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/x3uyxibk

### 思路

首先想到建图，将 $i$ 向 $p_i$ 连边，那么题目就等价于将这个图变为一个由 $n+m$ 个自环。

因为只能交换前面的 $n$ 个点与后面的 $m$ 个点，因此需要对这个图做一些处理。考虑将前半部分的点染成红色，将后半部分的点染色，那么只有在两个点颜色不同的时候才能完成一次交换。

考察这个图的结构，发现每个点的入度与出度都为 $1$，即这个图是一个由许多环构成的图。

不妨对焦一个由两种颜色组成的图。我们贪心的去使每个点都成为自环，那么不难发现至少需要 $k-1$ 次操作，才能将一个点数为 $k$ 的环变为 $k$ 个自环，也就是目标状态。

这时我们再来看纯色环，会发现一个大问题，就是这个环内部无法进行任何交换（因为没有异色点对）。于是，我们不得不改变策略，引入这个环外部的异色点，使其变为一个异色环，然后在进行交换。我们依旧贪心的去选，如果同时有一个纯红色的环与一个纯蓝色的环，发现把这两个环拼起来一定是优于把一个红色环与一个双色环拼起来的。

那么，经过一系列的操作，我们最终得到了 $x$ 个双色环，此时还需要 $n + m - x$ 次操作就可以达到目标目标状态。

考虑将所有单色环转化为双色环的总操作数。不妨设有 $r$ 个红色环，有 $b$ 个蓝色环，那么它们两两之间可以生成 $\min(r,b)$ 个双色环，剩下的 $\max(r,b) - \min(r,b)$ 个单色环需要与已有的双色环合并。

这样，我们就得到了答案：$n+m-x+(\min(r,b) + \max(r,b) - \min(r,b))$。又因为 $x = t -(r+b)+ \min(r,b)$，其中 $t$ 表示初始时环的总数，因此答案可以进一步化简为 $n + m - t + 2 \times \max(a,b)$。

注意：上文中提到的“单色环”均为大小大于 $1$ 的环。因为若一个环的大小等于 $1$，它就是一个自环，没必要再做变换。

### 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define ioimprove(); ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
#define FILE(x); freopen(x".in","r",stdin);freopen(x".out","w",stdout);
int n,m,p[214514],ring,white,black,vis[214514],color[214514];
signed main()
{
	ioimprove();
	cin>>n>>m;
	for(int i = 1;i <= n + m;i++) cin>>p[i],color[i] = (i <= n);
	for(int i = 1;i <= n + m;i++)
		if(!vis[i])
		{
			int nxt = i,siz = 0,sum = 0;
			do
			{
				sum += color[nxt];
				siz++;
				vis[nxt] = 1; 
				nxt = p[nxt]; 
			}while(nxt != i);
			ring++;
			if(sum == 0 && siz > 1) white++;
			else if(sum == siz && siz > 1) black++;
		}
	cout<<n + m - ring + 2ll * max(black,white);

	return 0;
}
```

---

### 题解 4：题解：AT_arc124_d [ARC124D] Yet Another Sorting Problem

- 作者：stripe_python（UID 928879）
- 发布时间：2025-09-13 15:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/yjqdc7n5

本题解摘自 [OI 中的数学基础](https://www.luogu.com.cn/article/bhxqoy6g)。属于还未更新的第二版内容。

看到排列对换问题，要想到图论建模，也就是把当前位置和目标位置连边。对于本题，我们把 $i$ 和 $p_i$ 之间连一条边。

设前 $n$ 个点为红点，后 $m$ 个点为白点。对 $(x,y)$ 进行一次对换就是交换 $x,y$ 的出点。以第二个样例为例：

![](https://cdn.luogu.com.cn/upload/image_hosting/zue3jk1v.png)

如果交换 $(2, 9)$，那么新图为

![](https://cdn.luogu.com.cn/upload/image_hosting/ver6cgiw.png)

如果交换 $(5,9)$，则新图为

![](https://cdn.luogu.com.cn/upload/image_hosting/1rk6jvyz.png)

我们可以发现两条结论：

1. 如果交换两个不在同一连通块内的点，则等价于在一个环上插入一条链。
2. 如果交换两个在同一连通块内的点，则原环在两个位置断开分裂为两个独立环。

最终的目标是做出 $n$ 个自环。我们可以发现：对于一个大小为 $n$ 的异色环，因为每次操作需要保留一对异色点，总次数为 $n-1$。

对于一个大小为 $n$ 的同色环，需要借助外部力量完成交换，最小次数是 $n+1$。有一种做法是对于两个异色的同色环一起操作，先将两个环合并为一个大的异色环再消除，总次数为二者大小之和。于是我们先做完异色环，然后按大小排序贪心即可。复杂度 $O(n \log n)$。

```cpp
const int N = 2e5 + 5;
int n, m, p[N], fa[N];
int find(int x) {return x == fa[x] ? x : fa[x] = find(fa[x]);}
vector<int> r[N], a, b;

void _main() {
	cin >> n >> m;
	iota(fa + 1, fa + n + m + 1, 1);
	for (int i = 1; i <= n + m; i++) {
		cin >> p[i];
		fa[find(i)] = find(p[i]);
	}
	for (int i = 1; i <= n + m; i++) r[find(i)].emplace_back(i);
	int res = 0;
	for (int i = 1; i <= n + m; i++) {
		if (find(i) != i) continue;
		if (r[i].size() == 1) continue;  // 自环
		if (r[i].back() <= n) a.emplace_back(r[i].size());  // 红色环
		else if (r[i][0] > n) b.emplace_back(r[i].size());  // 白色环
		else res += r[i].size() - 1;
	}
	sort(a.begin(), a.end(), greater<int>()), sort(b.begin(), b.end(), greater<int>());
	int la = a.size(), lb = b.size();
	for (int i = 0; i < min(la, lb); i++) res += a[i] + b[i];
	for (int i = min(la, lb); i < max(la, lb); i++) res += (i < la ? a[i] : b[i]) + 1;
	cout << res;
}
```

---

### 题解 5：[AT_arc124_d] [ARC124D] Yet Another Sorting Problem 题解

- 作者：aeiouaoeiu（UID 475432）
- 发布时间：2025-09-12 22:02
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3t1f411s

连边 $(i,a_i)$，则图形成若干个环，称 $i\le n,a_i>n$ 或 $i>n,a_i\le n$ 的边为 $1$ 边，其余为 $0$ 边。

考虑包含 $1$ 边的环，显然只能沿着 $1$ 边交换，进行一次操作之后，可以发现出现了一条新的 $1$ 边，重复执行操作，可以证明这样的环经过环长 $-1$ 次操作就可以将每个点都变为自环。

考虑不包含 $1$ 边的环，则需要进行一次操作将这个环并入一个 $1$ 环或者一个自环，设被并入的环长度为 $a$，并入的环长度为 $b$，则需要进行 $1+a+b-1=a+b$ 次操作，而被并入的环本身只需 $a-1$ 次操作，也就是说，不包含 $1$ 边的环会贡献环长 $+1$ 次操作。

但是，如果有两个 $0$ 环分居 $n,m$ 两侧，可以通过合并这两个环来形成一个新的 $1$ 环，这样操作数依然是 $a+b$，但是对于原先的贡献而言，一共减少了 $2$，所以需要尽可能提取出这样的环对，即最终减少 $2\min(c_1,c_2)$ 次操作。

时间复杂度 $\mathcal{O}(n)$。

::::info[code]
```cpp
#include<bits/stdc++.h>
#define mp make_pair
#define pb emplace_back
#define pob pop_back
using namespace std;
typedef long long ll;
typedef __int128 LL;
typedef double db;
const ll maxn=300007,ee=1e18;
ll n,m,a[maxn],ans,vis[maxn],f1,f2;
int main(void){
	//freopen("data.in","r",stdin);
	//freopen("data.out","w",stdout);
	ios::sync_with_stdio(0),cin.tie(0);
	cin>>n>>m;
	for(ll i=1;i<=n+m;i++) cin>>a[i];
	for(ll i=1,c,f;i<=n+m;i++)if(!vis[i]&&i!=a[i]){
		c=f=0;
		for(ll u=i;!vis[u];u=a[u]){
			vis[u]=1,c++;
			if((u<=n&&a[u]>n)||(u>n&&a[u]<=n)) f=1;
		}
		ans+=c+1-2*f;
		if(i<=n) f1+=1-f;
		else f2+=1-f;
	}
	cout<<ans-min(f1,f2)*2<<"\n";
	return 0;
}
```
::::

---

### 题解 6：题解：AT_arc124_d [ARC124D] Yet Another Sorting Problem

- 作者：Elairin176（UID 592238）
- 发布时间：2025-01-28 10:41
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/y08mwd8d

[Link](https://www.luogu.com.cn/problem/AT_arc124_d)   
比较套路。   
## 解法
看到排列，我们直接考虑 $i$ 向 $p_i$ 连边。   
> 注：如果我们这样建边，那么我们容易证明连出来的图由若干个孤立点和环组成。并且，环的点数和边数一致。利用这些性质可以方便地解题。

那么，一次交换操作实际上就对应着图上的两条边 $(u_1,v_1),(u_2,v_2)$ 变为 $(u_1,v_2),(u_2,v_1)$。    
我们给对应的点染上色，并记环的点数为 $size$，分为以下几种情况讨论：   
- 孤立点。这种情况无需考虑，因为已经在正确的位置上了。
- 异色环。（环上两种颜色的点均存在）这时我们易证操作次数最少为 $size-1$。（总能保留一对异色点）
- 同色环。（环上结点同色）这时如果我们直接交换那么操作次数是 $size+1$ 的。但是我们注意到，如果将一对异色的同色环同时操作，那么操作次数就变成了这两个环的 $size$ 之和。所以这时我们的策略如下：导出所有的黑白同色环，贪心地选取 $size$ 大的环合并，剩下的环直接交换。

CODE：     

```cpp
//luogu paste jo5j6ogx
cst int N=2e5;
int n,m,last[N+10],tot,p[N+10];
bool col[N+10];
struct edge{
	int u,nxt;
}a[N+10];
il void add(int u,int v){
	a[++tot].u=v;
	a[tot].nxt=last[u];
	last[u]=tot;
}
int siz[N+10],sum[N+10],cnt,ans;
vector<int>vec[2];
bool vis[N+10];
il void dfs(int u){
	if(vis[u]) ret;
	vis[u]=1;
	sum[cnt]+=col[u];siz[cnt]++;
	for(int i=last[u];i;i=a[i].nxt){
		int v=a[i].u;
		dfs(v);
	}
}
int main(void){
	ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
	n=read<int>();m=read<int>();
	for(int i=1;i<=n+m;i++){
		p[i]=read<int>();
		add(i,p[i]);
		col[i]=(i>n);
	}
	for(int i=1;i<=n+m;i++){
		if(vis[i]) continue;
		cnt++;dfs(i);
		if(siz[cnt]==1) continue;
		if(sum[cnt]==0) vec[0].emplace_back(siz[cnt]);
		else if(sum[cnt]==siz[cnt]) vec[1].emplace_back(siz[cnt]);
		else ans+=siz[cnt]-1;
	}
	sort(vec[0].begin(),vec[0].end(),[](cst int&x,cst int&y){ret x>y;});
	sort(vec[1].begin(),vec[1].end(),[](cst int&x,cst int&y){ret x>y;});
	int s0=vec[0].size(),s1=vec[1].size(),p0,p1;
	for(p0=0,p1=0;p0<s0&&p1<s1;p0++,p1++) ans+=vec[0][p0]+vec[1][p1];
	for(;p0<s0;p0++) ans+=vec[0][p0]+1;
	for(;p1<s1;p1++) ans+=vec[1][p1]+1;
	write(ans);
	ret 0;
}
```
[Record(Atcoder)](https://atcoder.jp/contests/arc124/submissions/62167172)

---

### 题解 7：【玫瑰】

- 作者：WeWantToRun（UID 224129）
- 发布时间：2024-08-23 21:44
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/s7gx1z0h

设前 $n$ 个点为红色，后 $m$ 个点为蓝色。

观察样例一可以发现，一个大小为 $t$ 的非同色环一定只需要 $t-1$ 次操作即可复原，因为显然可以构造操作序列使得每次交换两个异色点。

然后考虑同色环。一个简单的大小为 $t$ 的同色环显然交换一次之后会变成一个大小为 $t+1$ 的非同色环，因此操作次数是 $t+1$ 次。但是我们可以将两个大小分别为 $x$ 和 $y$ 的异色同色环配对，就只需要进行一次第一个操作，然后形成一个大小为 $x+y$ 的同色环，因此操作次数总计是 $x+y$ 次。

所以总的考虑，非同色环和孤立点操作次数比点数少一次，配对环操作次数等于点数，未配对同色环操作次数比点数多一次，并查集维护环的颜色即可。时间复杂度 $O(n\alpha(n))$。

---

### 题解 8：题解：AT_arc124_d [ARC124D] Yet Another Sorting Problem

- 作者：Imerance1018（UID 1016560）
- 发布时间：2026-11-18 22:44
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/tyjplqik

首先考虑无限制交换，最优显然是在置换环上做交换。因此先考虑把排列的置换环建出来。

假如某个环上同时有 $\le n$ 和 $>n$ 的点，可以直接把这个环删空：具体地，先使用 $\le n$ 的点把 $>n$ 的点删的只剩 $1$ 个，然后用这个 $>n$ 的点把剩下 $\le n$ 的点删空即可，这样就取到了下界。

但是会存在清一色 $\le n$ 或 $>n$ 的环。记它们的个数分别为 $c_1$，$c_2$。首先可以把两个相对应的环合并成一个合法环，一共能合并 $\min(c_1,c_2)$ 个，同时带来了 $\min(c_1,c_2)$ 次合并环的贡献，以及 $\min(c_1,c_2)$ 次多余消环的贡献。剩下多出来的环则需要合并到合法环上，多出来的贡献是 $2 \times (\max(c_1,c_2)-\min(c_1,c_2))$，因此总贡献就是 $2 \times \max(c_1,c_2)$。

直接模拟上述做法即为 $O(n)$。

::::success[Code]
```cpp
#include<bits/stdc++.h>
#define int long long
#define all(v) v.begin(),v.end()
#define pb emplace_back
#define rep(i,a,b) for(int i=(a);i<=(int)(b);i++)
using namespace std;
const int N=2e5+10;
int n,m,a[N];
int c1,c2,c3,ans;
bool vis[N];
signed main()
{
    ios::sync_with_stdio(false),cin.tie(0),cout.tie(0);
    cin>>n>>m;
    rep(i,1,n+m) cin>>a[i];
    rep(i,1,n+m)
    {
        if(vis[i]) continue;
        int x=i,cnt1=0,cnt2=0,len=0;
        while(!vis[x]) cnt1+=(x<=n),cnt2+=(x>n),len++,vis[x]=1,x=a[x];
        ans+=len-1;
        if(len==1) continue;
        if(cnt1&&cnt2) c3++;
        else if(cnt1) c1++;
        else c2++;
    }
    if(!c1&&!c2) return cout<<ans<<"\n",0;
    else if(!c1||!c2) return cout<<ans+2*c1+2*c2<<"\n",0;
    else return cout<<ans+2*max(c1,c2)<<"\n",0;
    return 0;
}
````
::::

---

### 题解 9：题解：AT_arc124_d [ARC124D] Yet Another Sorting Problem

- 作者：ACehomoxue（UID 729457）
- 发布时间：2026-09-09 19:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/txangphw

我们把排列弄成建边，$[1, n]$ 为黑点剩下为白点，那么就相当于给出你一个用黑白点和边弄出来的环，可以交换两个黑白点的边指向的位置，使得最后的图变成一堆自环。对于既有黑点又有白点的环，假设大小为 $x$，手玩一下容易知道最少 $x - 1$ 次可以全弄成自环。否则，如果全是白点，那么要找一个全是黑点的环或者一个黑色自环交换一次，那么就可以变成有黑有白的环。那么现在算答案就简单了，设白环有 $x$ 个黑的有 $y$ 个，一共有 $i$ 个环，根据上面的结论不难发现答案为 $n + m - i + \max(x, y)$。环可以用并查集维护，做完了。

[code](https://atcoder.jp/contests/arc124/submissions/78937000)

---

