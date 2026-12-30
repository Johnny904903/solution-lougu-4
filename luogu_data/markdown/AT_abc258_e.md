# AT_abc258_e [ABC258E] Packing Potatoes

- 难度：提高+/省选−（difficulty=4）
- 标签：模拟
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc258_e

## 题目描述

有 $10^{100}$ 个土豆依次在传送带上流过，每次流过一个。每个土豆的重量由长度为 $N$ 的数列 $W = (W_0, \dots, W_{N-1})$ 给出，第 $i\ (1 \leq i \leq 10^{100})$ 个流过的土豆的重量为 $W_{(i-1) \bmod N}$。这里，$(i-1) \bmod N$ 表示 $i-1$ 除以 $N$ 的余数。

高桥君首先准备一个空箱子，并按照以下规则依次将土豆装入箱中：

- 将土豆放入箱子中。如果箱中土豆的总重量达到或超过 $X$，则给该箱盖上盖子，并重新准备一个空箱子。

给定 $Q$ 个询问。对于第 $i\ (1 \leq i \leq Q)$ 个询问，给出正整数 $K_i$，请你求出第 $K_i$ 个被盖上盖子的箱子中装有多少个土豆。可以证明，在本题的约束下，被盖上盖子的箱子至少有 $K_i$ 个。

## 输入格式

输入以如下格式从标准输入读入。

> $N$ $Q$ $X$ $W_0$ $W_1$ $\ldots$ $W_{N-1}$  
> $K_1$  
> $\vdots$  
> $K_Q$

## 输出格式

输出 $Q$ 行。第 $i\ (1 \leq i \leq Q)$ 行输出第 $i$ 个询问的答案。

## 样例

### 样例输入 #1

```text
3 2 5
3 4 1
1
2
```

### 样例输出 #1

```text
2
3
```

### 样例输入 #2

```text
10 5 20
5 8 5 9 8 7 4 4 8 2
1
1000
1000000
1000000000
1000000000000
```

### 样例输出 #2

```text
4
5
5
5
5
```

## 提示

## 约束

- $1 \leq N, Q \leq 2 \times 10^5$
- $1 \leq X \leq 10^9$
- $1 \leq W_i \leq 10^9\ (0 \leq i \leq N-1)$
- $1 \leq K_i \leq 10^{12}\ (1 \leq i \leq Q)$
- 所有输入均为整数

## 样例解释 1

高桥君在盖上第 $2$ 个箱子之前的操作如下：

- 准备一个空箱子。
- 将第 $1$ 个土豆放入箱子，箱中土豆总重量为 $3$。
- 将第 $2$ 个土豆放入箱子，箱中土豆总重量为 $3 + 4 = 7$，达到 $X = 5$，因此给箱子盖上盖子。
- 准备一个新的空箱子。
- 将第 $3$ 个土豆放入箱子，箱中土豆总重量为 $1$。
- 将第 $4$ 个土豆放入箱子，箱中土豆总重量为 $1 + 3 = 4$。
- 将第 $5$ 个土豆放入箱子，箱中土豆总重量为 $1 + 3 + 4 = 8$，达到 $X = 5$，因此给箱子盖上盖子。

第 $1$ 个被盖上的箱子里有 $2$ 个土豆，第 $2$ 个被盖上的箱子里有 $3$ 个土豆。

由 ChatGPT 4.1 翻译

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：[ABC258E] Packing Potatoes 题解

- 作者：FXT1110011010OI（UID 518899）
- 发布时间：2022-11-23 09:03
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/dnv4nd7y

## 具体思路

暴力很好想，就是模拟，装满就下一包，一直装到第 $k$ 袋。

但是我们可以发现，确定了起点，终点就是固定的，也就是说最多只有 $n$ 个起点和 $n$ 个终点。容易发现，前 $n + 1$ 次打包中一定有循环节（最差情况下，如果前 $n$ 次打包起点都不同，那第 $n + 1$ 次一定会与前面重复）。

我们可以模拟 $n$ 次找出 $n$ 个循环节，每次用二分找一下终点位置即可。具体见代码。

## code

```cpp
#include <bits/stdc++.h>
using namespace std;

typedef long long LL;
const LL N = 4e5 + 10;

LL n, q, x;
LL w[N], sum, s[N];
LL now, xh[N]; // now记录起点，xh记录前n项的答案
LL tmp, res[N], cnt; // res记录循环节的答案

int main()
{
    scanf("%lld%lld%lld", &n, &q, &x);
    for (LL i = 0; i < n; i ++ )
    {
        scanf("%lld", &w[i]);
        w[i + n] = w[i]; //因为是循环，所以要复制一遍
        sum += w[i];
    }
    for (LL i = 0; i < n * 2; i ++ ) s[i] = i == 0 ? w[i] : s[i - 1] + w[i]; // 前缀和
    for (LL i = 0; i < n; i ++ )
    {
        xh[i] = x / sum * n; // x > s
        LL t; // 终点位置
        if (x % sum) t = lower_bound(s + now, s + n * 2, (now == 0 ? x % sum : s[now - 1] + x % sum)) - s;
        else t = now - 1;
        xh[i] += t - now + 1;
        now = (t + 1) % n; // 更新起点
    }
    tmp = now; // 此时的now必与之前的某个起点相同
    while (1)
    {
        res[cnt] = x / sum * n;
        LL t;
        if (x % sum) t = lower_bound(s + now, s + n * 2, (now == 0 ? x % sum : s[now - 1] + x % sum)) - s;
        else t = now - 1;
        res[cnt ++ ] += t - now + 1;
        now = (t + 1) % n;
        if (tmp == now) break;
    }
    while (q -- )
    {
        LL k;
        scanf("%lld", &k);
        k -- ; // 从第0次开始才能取余！！！
        if (k < n) printf("%lld\n", xh[k]);
        else printf("%lld\n", res[(k - n) % cnt]); // 一定在循环节里
    }
    return 0;
}
```

---

### 题解 2：题解：AT_abc258_e [ABC258E] Packing Potatoes

- 作者：F_L_Bird（UID 1284582）
- 发布时间：2025-08-16 09:48
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/exfohjgr

# Solution AT_abc258_e Packing Potatoes

## 零：写在前面

感觉有很多题解讲的不算非常详细（尤其是处理循环节部分个人看着有点绕），所以决定发一份~~事无巨细~~个人感觉比较详细的题解。

## 一：题意

有很多个土豆（数量可以近似看成正无穷），他们的质量在 $w_{1},w_{2}, \cdots ,w_{n}$ 间循环，现在你要将他们按顺序装盒，步骤如下：

1. 准备一个空箱子。
2. 不断往里面装土豆，直到土豆质量之和大于 $X$。
3. 重复以上循环。

问第 $K$ 个盒子里面有多少个土豆。

## 二：思路

看到题面中出现类似“循环”之类的字眼，我们很容易想到答案很有可能是循环的。也就是说：从某一个箱子开始（可能是第一个），每个箱子中土豆的数量会形成一个循环。

这个结论其实也不难证明（哪怕你手玩样例也能发现这个规律）。首先，我们可以确定：如果知道了某一个盒子第一个装进去的土豆的序号（注意是序号而不是重量），那么我们就可以知道这个盒子里的最后一个土豆的序号，并且这个序号是唯一确定的（因为每个箱子的重量上界是确定的，土豆的质量也是确定的）。

也就是说，对于每一个不同的起点 $1,2, \cdots ,n$，其都有一个对应的终点 $p_{1},p_{2, }\cdots ,p_{n}$，并且每个终点也唯一确定了下一个起点，所以箱子中土豆的数量是一定会循环的。

如果你需要更严谨的证明，我们可以从操作本身下手：

注：证明中的 $(u,v)$ 表示图中从节点 $u$ 到节点 $v$ 的有向边。

1. 从 $1$ 号土豆出发，一直装到 $p_{1}$ 号土豆，想象我们有一张有向图 $G$，其中有 $n$ 个点，我们连一条有向边 $(1,p_{1})$。
2. 下一步，我们从 $p_{1} + 1$ 出发，装到 $p_{p_{1 + 1}}$ 号土豆，于是，我们在图中连一条有向边 $(p_{1} + 1,p_{p_{1 + 1}})$。
3. 以此类推，我们重复以上操作，直到有一条边指向一个出度为 $1$ 的节点（也就是曾经出发过的起点），此时图中存在一个环，也就是答案出现了循环。
4. 因为图中只有 $n$ 个节点，所以最多连 $n$ 条边后，所有的节点都曾经作为起点，此时图中每条边都指向一个作为有向边起点的节点，也就是说图中必定存在一个环。

通过以上证明，我们证明了至多在 $n$ 个盒子之后，盒子中土豆的数量会循环。

## 三：实现

我们考虑处理出前 $n$ 个盒子中土豆的数量，接着处理从 $n + 1$ 个盒子开始，土豆数量的循环。由于数据很大，我们肯定不能直接暴力统计每一个土豆。

考虑将一轮中（这里的轮指的是土豆质量的循环）的所有土豆分成一组，求出这些土豆质量之和。如果我们往箱子中成组地丢这些土豆，那么放完一组之后，下一个土豆的下标是不变的。

设 $sum$ 表示一组土豆的总质量，那么一个箱子里的土豆数量就是 $\lfloor \dfrac{X}{sum} \rfloor \times n + r$，其中 $r$ 表示装完成组的土豆之后至少还需要装多少个“散装”的土豆。不难发现 $r < n$（因为如果 $r \geq n$，那么设 $r = kn + b$，我们可以再往里面装 $k$ 组土豆，令 $r \gets b$，则 $r = b < n$）。

因为土豆的质量数也是循环的，所以我们要拿出两组土豆，对这两组土豆的质量求前缀和（类似拆环成链的做法），在前缀和数组中二分出最小的大于 $X - \lfloor \dfrac{X}{sum} \rfloor \times sum$（也就是装完成组地土豆之后剩下还要装的质量）的数的下标，就可以处理出前 $n$ 个箱子以及之后的循环节的答案。

之后单次询问复杂度是 $\operatorname{O}(1)$ 的，时间复杂度 $\operatorname{O}(n\log_{2}n + q)$。

代码细节很多，详见注释（其实我也是对着题解做的……所以代码跟题解中的某一篇很像，千万不要骂我 QAQ）：

```cpp
#include<iostream>
using namespace std;

int n,q,x,w[200005];
long long sum[400005],ans[200005],circle[200005];		//ans记录前n个盒子的答案，circle记录循环节中的答案

int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cin>>n>>q>>x;
	for(int i = 1;i <= n;i += 1)
	{
		cin>>w[i];
		sum[i] = sum[i - 1] + w[i];
	}
	for(int i = 1;i <= n;i += 1)	//处理出两倍长度的前缀和
	{
		sum[i + n] = sum[i + n - 1] + w[i];
	}
	int t = 0;		//记录上一次装盒的最后一个土豆的下标
	for(int i = 1;i <= n;i += 1)	//统计前n个盒子的答案
	{
		ans[i] += x / sum[n] * n;
		if(x % sum[n] != 0)			//如果装整组的土豆可以直接装满，则不需要再去二分
		{
			int pos = lower_bound(sum + 1 + t,sum + 1 + 2 * n,x % sum[n] + sum[t]) - sum;	//二分的值可以自己推导一下，当然后面会解释的
			ans[i] += (pos - t);
			t = pos % n;
		}
	}
	int idx = t,cnt = 0;		//idx记录循环的开始
	while(true)			//处理n个盒子之后循环的答案
	{
		cnt += 1;
		circle[cnt] += x / sum[n] * n;
		if(x % sum[n] != 0)
		{
			int pos = lower_bound(sum + 1 + t,sum + 1 + 2 * n,x % sum[n] + sum[t]) - sum;
			circle[cnt] += (pos - t);
			t = pos % n;
		}
		if(t == idx)		//如果处理的过程中某次处理到了同样的下标，则一次循环结束
		{
			break;
		}
	}
	while(q--)		//处理询问
	{
		long long k;
		cin>>k;
		if(k <= n)
		{
			cout<<ans[k]<<'\n';
		}
		else
		{
			cout<<circle[(k - n - 1) % cnt + 1]<<'\n';
		}
	}
	return 0;
}
```


因为 RMJ 寄掉了，这里给出我在 AtCoder 的[提交记录](https://atcoder.jp/contests/abc258/submissions/68500051)

## 四：写在最后

> 之前还以为 RMJ 的题目不能交题解 -_-||。
> 
> 前几天写了一篇 RMJ 的题解看到没办法保存就直接删掉了……

> 代码中二分的 `x % sum[n] + sum[t]` 来源如下：
> 
> `x % sum[n]` 即为装完整组的土豆之后剩下还需要的质量，但是不能直接二分这个值，因为前 $t$ 个土豆已经被装好了，于是我们要在二分的值上再加上 `sum[t]`。

---

### 题解 3：题解：AT_abc258_e [ABC258E] Packing Potatoes

- 作者：WritingLetter_Je80（UID 851495）
- 发布时间：2025-03-14 12:33
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/cl55vyh6

## 思路重点

因为土豆循环数固定，所以箱子中的**土豆数也必成循环**。

我们要先预处理好箱子中的土豆数的循环，再在 $q$ 次询问时 $O(1)$ 调用。

**请注意**，箱子的土豆数**未必是**从第一个土豆开始循环，如样例二，所以我们要把其抽象为混循环小数。

## code
```cpp
#include<bits/stdc++.h>
using namespace std;

typedef long long ll;
const int N=4*1e5+5;
int n;
ll x;
ll w[N];

int f[N];
vector<ll> b;//箱子的土豆数非循环+循环节部分 
int main(){
	cin.tie(0),cout.tie(0);
	
	int q;
	cin>>n>>q>>x;
	for(int i=1;i<=n;i++){
		cin>>w[i];
		w[i+n]=w[i];//循环 
	} 
	
	for(int i=1;i<=2*n;i++) w[i]+=w[i-1];//前缀和 
	int st=1,cs=1;//st是当前这箱的土豆开始位置，cs是当前箱数 
	while(!f[st]){//如果出现循环就退出查找 
		f[st]=cs;//为了保存循环部分的开始位置（前面的是不循环部分） 
		ll xh=x/w[n]*n; 
		ll xx=x%w[n];
		int p=lower_bound(w+1,w+2*n+1,xx+w[st-1])-w;//找到这箱要到哪个土豆 
		b.push_back(xh+(p-st+1));//存入土豆数 
		st=p%n+1;//下一箱的开始 
		cs++;//箱数+1 
	}
	
	while(q--){
		ll k;
		cin>>k;
		if(k<=f[st]) cout<<b[(k-1)%b.size()]<<"\n";//在非循环部分，直接输出 
		else cout<<b[(k-f[st])%(b.size()-f[st]+1)+f[st]-1]<<"\n";//减去非循环部分来计算，最后加上非循环的部分
	}
	return 0;
}
```

---

### 题解 4：ABC258E题解

- 作者：xqh07（UID 333785）
- 发布时间：2023-09-27 09:53
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/zf1db79o

# 具体思路：
  
首先，我们可以通过前缀和上二分，预处理出以每一个编号的土豆为开头，箱子最终装的土豆个数以及下一个箱子的第一个土豆编号。

根据抽屉原理，在装了至多 $n+1$ 个土豆后，必有循环节出现。

将循环开始的土豆编号和循环节长度记录下来，就可以做到 $O(1)$ 回答询问。

时间复杂度 $O(n\log_{}{n} +q)$。

## Code：

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
int n, q, x, a[200005], s[200005], nxt[200005], ans[200005], cnt;
int vis[200005], rve[200005], st, cyc;
signed main()
{
	scanf("%lld%lld%lld", &n, &q, &x);
	for(int i = 1; i <= n; i++) 
	{
		scanf("%lld", &a[i]);
		s[i] = s[i - 1] + a[i];
	}
	for(int i = 1; i <= n; i++)
	{
		int y = s[n] - s[i - 1], z = x;
		if(y >= x)
		{
			int pos = lower_bound(s + 1, s + n + 1, s[i - 1] + x) - s;
			nxt[i] = pos % n + 1;
			ans[i] = pos - i + 1;
		}
		else
		{
			ans[i] += n - i + 1;
			z -= y;
			ans[i] += n * (z / s[n]);
			z %= s[n];
			int pos = lower_bound(s + 1, s + n + 1, z) - s;
			ans[i] += pos;
			nxt[i] = pos % n + 1;
		}
	}
	int i = 1;
	vis[1] = rve[1] = cnt = 1;
	while(1)
	{
		i = nxt[i];
		++cnt;
		if(vis[i])
		{
			st = vis[i], cyc = cnt - vis[i];
			break;
		}
		vis[i] = cnt, rve[cnt] = i;
	}
	while(q--)
	{
		int y;
		scanf("%lld", &y);
		if(y <= st)
			printf("%lld\n", ans[rve[y]]);
		else
			printf("%lld\n", ans[rve[st + (y - st) % cyc]]);
	}
	return 0;
}

```

---

### 题解 5：[ABC258E] Packing Potatoes 题解

- 作者：Tsawke（UID 362938）
- 发布时间：2022-12-13 19:08
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/5zmj1iek

# [[ABC258E] Packing Potatoes](https://www.luogu.com.cn/problem/AT_abc258_e) Solution

[TOC]

## [更好的阅读体验戳此进入](http://blog.tsawke.com?t=ABC258E)

## 题面

给定序列 $ W $，下标范围为 $ [0, n - 1] $。存在一个长度为 $ 10^{100} $ 的土豆序列，循环节为 $ n $，第 $ i $ 个土豆的重量为 $ W_{(i - 1) \bmod{n}} $。现在你需要用箱子装土豆，每个箱子装满则停止，即土豆重量恰好大于等于 $ X $ 时则停止。$ Q $ 组询问求第 $ k_i $ 个箱子装了多少个土豆。

## Solution

一道细节不少的找规律题。

首先不难发现，对于这个箱子，当你确定了从哪里开始装后，其最远能装到的位置也就确定了。我们考虑如何确定这个东西，不难想到做个前缀和然后二分，找到对应点开始的最长能取的长度，细节较多，如需要注意若长度仅为一初值需要判断。因为可能转回去所以可以将序列复制一份然后在这上面跑即可。

此时仍需要注意 $ X $ 可能很大以至于横跨多段，此处需要记录。此时我们即有 $ nxt $ 数组表示从该点开始取完土豆之后下一次需要从哪开始取。不难发现每个点有且仅有一条出边，则一定会成环，我们找到从 $ 1 $ 开始多少步后进入环，以及环长和每个位置的元素，最后对于每个询问判断一下是否进入环，未进入则直接调用，进入了则模一下找对应位置。中间细节很多，这道题本身的难度也就在细节上了，具体可以看代码。

复杂度卡在预处理上，最终复杂度 $ O(n \log n) $。

## Code

```cpp
#define _USE_MATH_DEFINES
#include <bits/stdc++.h>

#define PI M_PI
#define E M_E
#define npt nullptr
#define SON i->to
#define OPNEW void* operator new(size_t)
#define ROPNEW(arr) void* Edge::operator new(size_t){static Edge* P = arr; return P++;}

using namespace std;

mt19937 rnd(random_device{}());
int rndd(int l, int r){return rnd() % (r - l + 1) + l;}
bool rnddd(int x){return rndd(1, 100) <= x;}

typedef unsigned int uint;
typedef unsigned long long unll;
typedef long long ll;
typedef long double ld;

template < typename T = int >
inline T read(void);

int N, Q, X;
int W[410000];
ll sum[410000];
int nxt[210000];
ll siz[210000];
ll lftans(0);
bitset < 210000 > vis;
int pos[210000];
int mark[210000];
int pre[210000];

int main(){
    // freopen("in.txt", "r", stdin);
    N = read(), Q = read(), X = read();
    for(int i = 1; i <= N; ++i)sum[i] = sum[i - 1] + (W[i] = read());
    copy(W + 1, W + N + 1, W + N + 1);
    for(int i = N + 1; i <= N << 1; ++i)sum[i] = sum[i - 1] + W[i];
    ll tot = sum[N];
    lftans += ll(X / tot) * N;
    X %= tot;
    if(!X)lftans -= N, X += tot;
    for(int i = 1; i <= N; ++i){
        int l = i, r = N << 1, ans(i - 1);
        while(l <= r){
            int mid = (l + r) >> 1;
            if(sum[mid] - sum[i - 1] < X)ans = mid, l = mid + 1;
            else r = mid - 1;
        }nxt[i] = ans += 2;
        siz[i] = lftans + (nxt[i] - i);
        if(nxt[i] > N)nxt[i] -= N;
    }
    queue < int > path;
    int cur = 1, len = 0;
    while(!vis[cur]){
        path.push(cur);
        vis[cur] = true;
        mark[++len] = cur;
        cur = nxt[cur];
    }int cnt(0);
    while(path.front() != cur)pre[++cnt] = path.front(), path.pop();
    len = 0;
    while(!path.empty())pos[++len] = path.front(), path.pop();
    pos[0] = pos[len];
    while(Q--){
        ll K = read < ll >();
        if(K <= cnt)printf("%lld\n", siz[pre[K]]);
        else printf("%lld\n", siz[pos[(K - cnt) % len]]);
    }
    fprintf(stderr, "Time: %.6lf\n", (double)clock() / CLOCKS_PER_SEC);
    return 0;
}

template < typename T >
inline T read(void){
    T ret(0);
    int flag(1);
    char c = getchar();
    while(c != '-' && !isdigit(c))c = getchar();
    if(c == '-')flag = -1, c = getchar();
    while(isdigit(c)){
        ret *= 10;
        ret += int(c - '0');
        c = getchar();
    }
    ret *= flag;
    return ret;
}
```

## UPD

update-2022_12_13 初稿

---

### 题解 6：题解：AT_abc258_e [ABC258E] Packing Potatoes

- 作者：xzy090626（UID 562119）
- 发布时间：2024-07-22 14:42
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/43irr1d7

猜个结论，显然每个箱子的重量会形成循环，而循环节长度是 $O(n)$ 的。实际上这一点也很容易证明，因为以每个土豆为起点的取法显然只有一种，那么总共的不同取法最多也就只有 $n$ 种，那么循环节最大也就是 $n$。

那么怎么快速求循环节呢？我们先断环为链，复制一遍；求了前缀和之后二分求第一个 $\geq X$ 的位置，就可以 $O(\log n)$ 求前 $n$ 个箱子的重量了。

但是有个问题：注意到 $X$ 可能会非常大，前缀和可能不够；这个时候我们用 $X$ 对 $n$ 个土豆质量总和取模，就避免了这一问题，可以发现它对于最终结果没有影响。


```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N = 4e5 + 7;
int n,q,x;
int a[N],s[N],w[N];
signed main(){
	cin>>n>>q>>x;
	for(int i=1;i<=n;++i){
		cin>>w[i];
		w[i+n] = w[i];//复制，断环为链
	}
	for(int i=1;i<=2*n;++i) w[i] += w[i-1];//前缀和
	int p = 1,len = 1;
	for(int i=1;!s[p];++i,++len){//找循环节
		// p 是每个箱子中第一个土豆
		s[p] = i;//s[p] 代表以 p 为第一个土豆的箱子的编号
		int d = lower_bound(w,w+2*n+1,w[p-1]+x%w[n])-w; //找到右端点的土豆位置
		a[i] = d - p + 1 + x/w[n]*n;//每个箱子装的数量
		p = d % n + 1;
	}
	int l = len - s[p], h = s[p];
	// l 是循环节的长度
	// h 是进入循环前面的箱子数量，它们只会出现一次
	while(q--){
		int k;cin>>k;
		if(k>=h) k = (k-h) % l + h;//找到编号，因为答案 a[] 下标是按照访问顺序来的
		cout<<a[k]<<'\n';
	}
  return 0;
}
```
找循环的过程其实比较复杂，可以结合代码进行理解。大致过程就是先通过二分确定每一个箱子的土豆数量，同时按访问顺序记录每一个箱子的答案。然后记录循环节长度和循环起始点，注意最开始访问的一段前缀可能不属于循环，要特殊处理。

---

### 题解 7：题解：AT_abc258_e [ABC258E] Packing Potatoes

- 作者：tsh_qwq（UID 1485346）
- 发布时间：2025-03-17 19:22
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/nuypin5g

叒是学校周测的题目，赛时莫名其妙错了，赛后改成 lower_bound 过了，玄学。   

### 问题分析
有 $n$ 个土豆，每个土豆有对应的重量 $w_i$，土豆循环排列。不难发现，从第 $i$ 个土豆开始装的箱子的结尾与重量是固定的。根据容斥原理得知，循环节长度一定 $\le n$，即装了 $n+1$ 个土豆之后一定会出现循环。我们只需要用二分找一下终点位置，再计算出循环的每一项，即可做到 $O(1)$ 查询。

### 代码
```cpp
#include<bits/stdc++.h>
#define int long long
#define endl "\n"
using namespace std;
int n,k,q,x,top; 
int w[400005],ww;
int f[200005];
int b[200005],an[200005];
int rp;
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	
	rp++;
	
	cin>>n>>q>>x;
	
	for(int i=1;i<=n;i++)
	{
		cin>>w[i];
		w[i+n]=w[i];
	}
	for(int i=1;i<=2*n;i++)
	{
		w[i]+=w[i-1];
	}
	
	int qwq=w[n],now=1;
	
	for(int i=1;!f[now];i++)
	{
		top++;
		f[now]=i;
		int d=lower_bound(w,w+2*n+1,w[now-1]+x%qwq)-w;
		an[i]=(d-now+1)+x/qwq*n;
		now=d%n+1;
	}
	
	int len=top-f[now]+1;
	
	while(q--)
	{
		cin>>k;
		if(k>=f[now])
		{
			k=(k-f[now])%len+f[now];
		}
		cout<<an[k]<<endl;
	}
	return 0;
}
```

---

### 题解 8：题解：AT_abc258_e [ABC258E] Packing Potatoes

- 作者：Claire0918（UID 660816）
- 发布时间：2024-08-21 15:38
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/amh4n0f5

我们注意到从一个位置 $i$ 开始装时，下一次开始装的位置是固定的，而最多只有 $n$ 个位置，在此之后会出现循环。我们只需要对于每一个位置处理出下一次开始装的位置即可。

我们注意到装的过程具有单调性，处理时考虑二分结束位置。

时间复杂度 $\mathcal{O}(n \log n)$。注意在开头可能有一些不进入循环。

Code：
```cpp
#include<bits/stdc++.h>
#define mem(a, v) memset(a, v, sizeof(a));

using namespace std;

const int maxn = 2e5 + 10;

int n, q, x, len;
int a[maxn], vis[maxn];
long long pre[maxn];
vector<int> res;

int main(){
    scanf("%d %d %d", &n, &q, &x);
    for (int i = 1; i <= n; i++){
        scanf("%d", &a[i]);
        pre[i] = pre[i - 1] + a[i];
        vis[i] = -1;
    }
    vis[n] = 0;
    for (int pos = 1;;){
        if (pre[n] - pre[pos - 1] >= x){
            const int nex = lower_bound(pre + pos, pre + n + 1, x + pre[pos - 1]) - pre;
            res.push_back(nex - pos + 1);
            if (~vis[nex]){
                len = vis[nex];
                break;
            }
            vis[nex] = res.size();
            pos = nex % n + 1;
        }else{
            const int left = x - pre[n] + pre[pos - 1];
            const int t = left / pre[n], r = lower_bound(pre, pre + n + 1, left - t * pre[n]) - pre;
            res.push_back(n - pos + 1 + t * n + r);
            if (~vis[(r + n + 1) % n - 1]){
                len = vis[(r + n + 1) % n - 1];
                break;
            }
            vis[(r + n + 1) % n - 1] = res.size();
            pos = r + 1;
        }
    }
    while (q--){
        long long k;
        scanf("%lld", &k);
        if (k <= len){
            printf("%lld\n", res[k - 1]);
        }else{
            k -= len;
            k = (k - 1) % (res.size() - len) + len;
            printf("%lld\n", res[k]);
        }
    }

return 0;
}
```

---

### 题解 9：题解：AT_abc258_e [ABC258E] Packing Potatoes

- 作者：GG_bom（UID 754302）
- 发布时间：2024-07-26 16:49
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/tnfiple6

## 本题思路：
这道题其实就是一个找规律的题目，我们预处理出来从每个数字开始到哪一个数字的和比 $x$ 大，然后处理中间有多少个数字（注意他是环，可以循环着选，处理中间有多少数字是特判一下）。

然后一个一个跳找循环节就可以了。
## 本题代码：
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int sum[2000005],siz[2010005],sl[2000005],vis[2000005],cnt;
int ls[2000005],pd[200005];
signed main(){
	int n,q,x;
	cin>>n>>q>>x;
	for(int i=1;i<=n;i++){cin>>sum[i];sum[i]+=sum[i-1];}
	for(int i=1;i<=n;i++){
		int num=sum[n]-sum[i-1];
		if(num>=x){
			int l=i,r=n,k=i;
			while(l<=r){
				int mid=(l+r)/2;
				if(sum[mid]-sum[i-1]<x)l=mid+1,k=mid;
				else r=mid-1;
			}
			if(sum[k]-sum[i-1]<x) k++;
			siz[i]=k+1;sl[i]=k-i+1;
			if(k==n) siz[i]=1;
		}
		else{
			sl[i]=n-i+1;
			int op=x;op=op-(sum[n]-sum[i-1]);
			sl[i]=(sl[i]+n*(op/sum[n]));
			op=op%sum[n];
			int l=1,r=n,k=n;
			while(l<=r){
				int mid=(l+r)/2;
				if(sum[mid]>=op) r=mid-1,k=mid;
				else l=mid+1;
			}
			if(k==1 && op==0) k=0;
			siz[i]=k%n+1;
			sl[i]+=k;
		}
//		cout<<siz[i]<<" "<<sl[i]<<endl;
	}
	int xh=0;
	for(int i=1;;i=siz[i]){
		if(vis[i]){xh=vis[i];break;}
		vis[i]=++cnt;
		pd[cnt]=i;
	}
	while(q--){
		int x;
		cin>>x;
		if(x<=cnt)cout<<sl[pd[x]]<<endl;
		else{
			x=x-(xh-1);
			int ans=0;
			int op=x%(cnt-xh+1);
			if(op==0) op=cnt-xh+1;
			cout<<sl[pd[xh-1+op]]<<endl;
		}
	}
	return 0;
}
```

---

### 题解 10：题解：AT_abc258_e [ABC258E] Packing Potatoes

- 作者：xukehg（UID 773878）
- 发布时间：2025-01-06 16:44
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/mzzt0jwh

简单题。

定义 $f_{i,j}$ 为从第 $i$ 个位置开始放 $2 ^ j$ 个箱子后，下一个箱子开始放的位置。$f_{i,0}$ 的计算是平凡的，简单二分即可。套路的倍增得 $f_{i,j} = f_{f_{i,j-1},j-1}$。对于每个 $k_i$ 求出从 $1$ 开始放 $k_i - 1$ 个箱子最终的位置并二分即可。

---

