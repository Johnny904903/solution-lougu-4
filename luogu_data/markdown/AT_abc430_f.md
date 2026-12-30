# AT_abc430_f [ABC430F] Back and Forth Filling

- 难度：提高+/省选−（difficulty=4）
- 标签：图论, 图论建模
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc430_f

## 题目描述

给定一个整数 $N$，以及一个由 $N-1$ 个 `L` 和 `R` 组成的字符串 $S$。

请考虑将整数写入 $N$ 个按一排排列的格子，满足以下条件：

- 每个格子上写一个整数。
- 每个整数 $1,2,\dots,N$ 恰好出现一次。
- 当 $S$ 的第 $i$ 个字符为 `L` 时，$i+1$ 被写在 $i$ 的左边。
- 当 $S$ 的第 $i$ 个字符为 `R` 时，$i+1$ 被写在 $i$ 的右边。

记 $C_i$ 为可以写在从左往右第 $i$ 个格子的整数的数量。求 $C_1,C_2,\dots,C_N$。

有 $T$ 组测试数据，请你对每组数据输出答案。

## 输入格式

输入从标准输入读入，格式如下：

$T$  
$\text{case}_1$  
$\text{case}_2$  
$\vdots$  
$\text{case}_T$

每一组测试数据包含一行：

$N$ $S$

## 输出格式

输出共 $T$ 行。

第 $i$ 行输出第 $i$ 组测试数据的答案，格式为：

$C_1$ $C_2$ $\dots$ $C_N$

## 样例

### 样例输入 #1

```text
5
5
RLLR
3
RL
2
L
3
RR
20
RLLLLLLLLRLRRLLLRLR
```

### 样例输出 #1

```text
2 4 3 4 2
2 2 1
1 1
1 1 1
5 9 13 14 15 17 18 19 19 20 20 19 19 18 17 16 14 12 9 5
```

## 提示

### 样例解释 1

本输入包含五组测试数据。

- 第一组数据，共有 $11$ 种填法，具体如下：
    - $(1,4,3,2,5)$
    - $(1,4,3,5,2)$
    - $(1,4,5,3,2)$
    - $(4,1,3,2,5)$
    - $(4,1,3,5,2)$
    - $(4,1,5,3,2)$
    - $(4,3,1,2,5)$
    - $(4,3,1,5,2)$
    - $(4,3,5,1,2)$
    - $(4,5,1,3,2)$
    - $(4,5,3,1,2)$
- 由此可得每个 $C_i$ 的值如下：
    - 第 $1$ 个格子可以放 $1,4$，共 $2$ 个整数。
    - 第 $2$ 个格子可以放 $1,3,4,5$，共 $4$ 个整数。
    - 第 $3$ 个格子可以放 $1,3,5$，共 $3$ 个整数。
    - 第 $4$ 个格子可以放 $1,2,3,5$，共 $4$ 个整数。
    - 第 $5$ 个格子可以放 $2,5$，共 $2$ 个整数。
- 第二组数据，共有 2 种填法如下：
    - $(1,3,2)$
    - $(3,1,2)$
- 第三组数据，只有 1 种填法 $(2,1)$。
- 第四组数据，只有 1 种填法 $(1,2,3)$。

### 数据范围

- $1 \le T \le 20000$
- $2 \le N \le 3 \times 10^5$
- $S$ 是长度为 $N-1$、只包含字符 `L` 和 `R` 的字符串。
- 对于所有测试数据，所有 $N$ 的总和不超过 $3 \times 10^5$。

由 ChatGPT 5 翻译

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：AT_abc430_f [ABC430F] Back and Forth Filling 题解

- 作者：lucasincyber（UID 867577）
- 发布时间：2025-11-25 17:13
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/kbqzv0c5

[题目传送门](https://www.luogu.com.cn/problem/AT_abc430_f)
## 思路
令 $i \to j$ 有边代表 $i$ 在 $j$ 的左边。

题目中的 $n - 1$ 个条件就可以变成一个 $n$ 个点的 DAG。那我们会发现，对于点 $u$，他的所有祖先节点都需要填在 $u$ 的左边，他的所有子孙节点都需要填在 $u$ 的右边。

那我们分别对正图和反图跑拓扑排序就可以得出每一个 $u$ 的祖先个数 $cntp_u$ 和子孙个数 $cnts_u$。那每一个 $u$ 都可以填在 $[cntp_u + 1, n - cnts_u]$ 这个区间中。用差分求解即可。注意多测清空。

时间复杂度 $\mathcal{O}(\sum n)$，可以通过此题。
## 代码
```cpp
#include <bits/stdc++.h>
using namespace std;

const int N = 3e5 + 5;

int t, n;
int cntp[N], cnts[N], deg[N], d[N];
char s[N];
vector<int> tr[N];

void solve()
{
	scanf("%d%s", &n, s + 1);
	for (int i = 1; i < n; i++)
	{
		if (s[i] == 'L') tr[i + 1].push_back(i), deg[i]++;
		else tr[i].push_back(i + 1), deg[i + 1]++;
	}
	queue<int> q;
	for (int i = 1; i <= n; i++)
		if (!deg[i]) q.push(i);
	while (q.size())
	{
		int u = q.front();
		q.pop();
		for (int v : tr[u])
		{
			cntp[v] += cntp[u] + 1;
			q.push(v);
		}
	}
	for (int i = 1; i <= n; i++)
		deg[i] = 0, tr[i].clear();
	for (int i = 1; i < n; i++)
	{
		if (s[i] == 'L') tr[i].push_back(i + 1), deg[i + 1]++;
		else tr[i + 1].push_back(i), deg[i]++;
	}
	for (int i = 1; i <= n; i++)
		if (!deg[i]) q.push(i);
	while (q.size())
	{
		int u = q.front();
		q.pop();
		for (int v : tr[u])
		{
			cnts[v] += cnts[u] + 1;
			q.push(v);
		}
	}
	for (int i = 1; i <= n; i++)
	{
		int l = cntp[i] + 1, r = n - cnts[i];
		if (l <= r)
		{
			d[l]++;
			if (r + 1 <= n) d[r + 1]--;
		}
	}
	for (int i = 1; i <= n; i++)
		d[i] += d[i - 1];
	for (int i = 1; i <= n; i++)
		printf("%d ", d[i]);
	printf("\n");
	for (int i = 0; i <= n + 1; i++)
		deg[i] = d[i] = cntp[i] = cnts[i] = 0, tr[i].clear();
}

int main()
{
	scanf("%d", &t);
	while (t--) solve();
	return 0;
}
```

---

### 题解 2：题解：AT_abc430_f [ABC430F] Back and Forth Filling

- 作者：ForgetOIDuck（UID 464712）
- 发布时间：2025-11-12 21:08
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/iwaaxd2c

### 题意

给定一个长为 $n-1$ 的只包含 `L` 和 `R` 的字符串，一个排列是合法的仅当对所有 $i$，字符串第 $i$ 位为 `L` / `R` 时，数 $i+1$ 在数 $i$ 的左边 / 右边。

对于每个位置，求所有合法排列中有哪几种数可能出现在这个位置。

### 思路

先找一个必要条件：假设一个数 $i$ 在字符串上左边有 $k$ 个连续的 `L`，说明 $i$ 右边必须要留下至少 $k$ 个空，对 `R` 或者右边的 `L` / `R` 同理。所以我们把 $i$ 可选的位置缩到了一个区间。

证明这个区间内每个位置都能取到 $i$ 应该是容易的。于是这是个充要条件。

具体地，我们设 $ls,rs$ 表示对于 $i$ 左 / 右最多要留多少个空，左边连续的 $k$ 个 `L` / `R` 加到 $rs$ / $ls$ 上；右边连续的 $k$ 个 `L` / `R` 加到 $ls$ / $rs$ 上。最后可能选选区间就是 $[ls + 1, n - rs]$。

我们可以对每个 $i$ 线性地求出左 / 右连续的 `L` / `R` 长度，然后进行区间加 $1$。因为不用在线所以差分就行。

时间复杂度 $O(n)$。

### 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
ll n, T, l[300002], r[300002], s[300002];
char p[300002];
int main() {
	cin >> T;
	while (T -- ) {
		cin >> n;
		for (ll i = 1; i <= n; i ++ ) l[i] = r[i] = s[i] = 0;
		for (ll i = 1; i < n; i ++ ) cin >> p[i];
		for (ll i = 2; i <= n; i ++ ) {
			if (p[i - 1] == p[i - 2]) l[i] = l[i - 1] + 1;
			else l[i] = 1;
		}
		for (ll i = n - 1; i; i -- ) {
			if (p[i] == p[i + 1]) r[i] = r[i + 1] + 1;
			else r[i] = 1;
		}
		for (ll i = 1, ls, rs; i <= n; i ++ ) {
			ls = 0, rs = 0;
			(p[i - 1] == 'L' ? rs : ls) += l[i];
			(p[i] == 'L' ? ls : rs) += r[i];
			s[ls + 1] ++, s[n - rs + 1] --;
		}
		for (ll i = 1; i <= n; i ++ ) s[i] += s[i - 1], cout << s[i] << " ";
		cout << "\n";
	}
}
```

---

### 题解 3：题解：AT_abc430_f [ABC430F] Back and Forth Filling

- 作者：残阳如血（UID 726139）
- 发布时间：2025-12-04 14:28
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/sbl26n4c

对于这种限制比较宽松的计数题首先考虑图论建模。

令边 $u\to v$ 表示 $u$ 在 $v$ 的左边，那么字符串就可以转化为 $n-1$ 条边，得到一张链状的图。

考虑记录每个点的前驱数量 $\text{pre}_u$ 和 $\text{nxt}_u$，那么 $u$ 可以填的位置为 $[\text{pre}_u+1,n-\text{nxt}_u]$，也就对这个答案区间产生 $1$ 的贡献。这个是可以使用差分轻松维护的。

考虑如何求前驱后继。先转化为就前驱。对于链状的 DAG 父亲贡献是可以直接相加的，直接做就完了。

时间复杂度 $O(n+m)$，[AC Link](https://atcoder.jp/contests/abc430/submissions/71426377)。

---

### 题解 4：题解：AT_abc430_f [ABC430F] Back and Forth Filling

- 作者：lzbzl（UID 973789）
- 发布时间：2025-11-18 11:01
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/h6hor3x8

### F Back and Forth Filling
#### 题意
给定一个数 $n$ 和长度为 $n-1$ 的字符串 $s$。考虑满足以下条件的长度为 $n$ 的数列：

- 每一位都有一个数。
- 从 $1$ 到 $n$ 的数都在数列中出现一次。
- 当第 $i$ 个字符为 `L` 时，$i+1$ 需要出现在 $i$ 的左边。
- 当第 $i$ 个字符为 `R` 时，$i+1$ 需要出现在 $i$ 的右边。

问每一位能填的数字数量。

#### 思路
对于连续一段相同的字符，其对应的数顺序一定是固定的。从这一点切入，计算对于每一个数，一定会出现在它左边和右边的数的个数，再减去总数就可以得到该数出现的区间。再用差分得到答案。用 $l_i$ 记录一定会出现在 $i$ 左边的数的数量，$r_i$ 记录一定会出现在 $i$ 右边的数的数量。每次先找到连续一段相同字符的长度，再对其中的信息进行更新。

没有复杂的操作，更多考验对题目的理解和思维能力。

代码：
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;

const int N=3e5+5;

int T,n,a[N],pre[N],l[N],r[N];

string s;

signed main()
{
    ios::sync_with_stdio(false);
    cin.tie(0),cout.tie(0);
    cin>>T;
    while(T--)
    {
        cin>>n>>s;
        s=" "+s+" ";
        for(int i=1;i<n;i++)
        {
            if(s[i]!=s[i+1])
            {
                int cnt=0;
                for(int j=i;j>=1;j--)
                {
                    if(s[i]!=s[j])break;
                    cnt++;
                }
                if(s[i]=='L')
                {
                    r[i+1]+=cnt;
                }
                else{
                    l[i+1]+=cnt;
                }
                int tmp=0;
                for(int j=i;j>=1;j--)
                {
                    if(s[i]!=s[j])break;
                    tmp++;
                    if(s[i]=='L')
                    {
                        l[j]+=tmp;
                        r[j]+=cnt-tmp;
                    }
                    else
                    {
                        l[j]+=cnt-tmp;
                        r[j]+=tmp;
                    }
                }
            }
        }
        for(int i=1;i<=n;i++)
        {
            pre[l[i]+1]++;
            pre[n-r[i]+1]--;
        }
        for(int i=1;i<=n;i++)pre[i]=pre[i]+pre[i-1],cout<<pre[i]<<" ";
        cout<<"\n";
        for(int i=0;i<=n+1;i++)
            pre[i]=l[i]=r[i]=0;
    }
    
    return 0;
}

```

---

### 题解 5：ABC430F Back and Forth Filling

- 作者：Folk（UID 1222554）
- 发布时间：2025-11-12 09:00
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/rmsr3zz7

## Solution
感觉比较经典。

考虑图论建模。用 $i \to i+1$ 表示 $i$ 在 $i + 1$ 的右侧。

然后因为只有 $n - 1$ 种关系，所以如果把边看成双向边的话其实是一棵树。

然后在你建出的 DAG 上，你的所有前驱都是要放在你前面的，所有后继都是要放在你后面的。把他们的数量求出来即可知道这个数可放置的区间。然后用差分统计答案即可。

求前驱和后继可以用拓扑排序简单求出。当然可能要建个反图。

## Code
```cpp
#include <bits/stdc++.h>

using namespace std;

const int N = 2 * 3e5 + 10;

int n, pre[N], suf[N], c[N], in[N], in1[N];
string s;
vector<int> e[N], g[N];

void solve()
{
    cin >> n >> s;
    for (int i = 1; i <= n; i++) e[i].clear(), g[i].clear(), pre[i] = suf[i] = c[i] = in[i] = in1[i] = 0;
    for (int i = 0; i < n - 1; i++) {
        if (s[i] == 'L') e[i + 1].push_back(i + 2), g[i + 2].push_back(i + 1), in[i + 2]++, in1[i + 1]++;
        else e[i + 2].push_back(i + 1), g[i + 1].push_back(i + 2), in[i + 1]++, in1[i + 2]++;
    }
    queue<int> q;
    for (int i = 1; i <= n; i++) if (!in[i]) q.push(i);
    while (q.size()) {
        int u = q.front(); q.pop();
        pre[u]++;
        for (auto v : e[u]) {
            pre[v] += pre[u];
            if (!--in[v]) q.push(v);
        }
    }
    for (int i = 1; i <= n; i++) if (!in1[i]) q.push(i);
    while (q.size()) {
        int u = q.front(); q.pop();
        suf[u]++;
        for (auto v : g[u]) {
            suf[v] += suf[u];
            if (!--in1[v]) q.push(v);
        }
    }
    for (int i = 1; i <= n; i++)
        c[suf[i]]++, c[n - pre[i] + 2]--;
    for (int i = 1; i <= n; i++) c[i] += c[i - 1], cout << c[i] << " ";
    cout << "\n";
}

int main()
{
    cin.tie(0)->ios::sync_with_stdio(false);
    int _; cin >> _;
    while (_--) solve();    
    return 0;
}
```

---

### 题解 6：题解：AT_abc430_f [ABC430F] Back and Forth Filling

- 作者：cheng2010（UID 1045879）
- 发布时间：2025-11-11 15:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/hza9m0u7

看完题容易想到拓扑排序。

遇到 `L` 就从 $i+1$ 到 $i$ 连一条边，`R` 反之。

那么一个点 $x$ 能出现的位置就是 $[f_x,n-g_x+1]$，$f$ 是能走到 $x$ 的点的个数，$g$ 为 $x$ 能走到的点的个数（都包括 $x$ 本身）

考虑 $f,g$ 怎么求，看起来 DAG 可达性问题只能 bitset，但是注意到每个点的度数只有 $2$，于是分类讨论，下面以 $f$ 为例，$g$ 同理。

1. 一进一出显然 $f$ 就是上一个点的 $f$ 再加一。

2. 两出。$f$ 就是 $1$。

3. 两入。考虑这个联通块的样子，如果还有一个点有两个出度且其他点都是一入一出，那么这个点的 $f$ 就是上两个点的 $f$ 的和再减一，因为此时这个连通块一定是由两条链拼一起的，否则不用减一，因为由于每个点的度数只有 $2$，那么不可能有一个点同时走到它们了。

于是讨论一下就做完了。

:::info[code]
实现的比较丑。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1e6+7;
int n;
string s;
vector<int> nxt[N];
vector<int> lst[N];
int st[N],top,id[N],ID,col[N],vis[N];
int pos;
int frm[N],to[N];
inline void dfs(int x,int ls)
{
	if(col[x]) return pos=2,void();
	st[++top]=x;
	col[x]=1;
	for(int v:lst[x])
		if(v!=ls)dfs(v,x);
	for(int v:nxt[x])
		if(v!=ls)dfs(v,x);
}
inline int getto(int x)
{
	if(to[x]) return to[x];
	to[x]=1;
	for(int v:nxt[x]) to[x]+=getto(v);
	return to[x];
}
inline int getfrm(int x)
{
	if(frm[x]) return frm[x];
	frm[x]=1;
	for(int v:lst[x]) frm[x]+=getfrm(v);
	return frm[x];
}
int ans[N];
inline void solve()
{
	cin>>n>>s;
	s=' '+s;
	for(int i=1;i<n;i++)
	{
		if(s[i]=='L')
		{
			nxt[i+1].push_back(i);
			lst[i].push_back(i+1); 
		}
		else
		{
			nxt[i].push_back(i+1);
			lst[i+1].push_back(i); 
		}
	}
	for(int i=1;i<=n;i++)
	{
		if(!col[i])
		{
			top=0;
			pos=1;
			dfs(i,0);
			ID++;
			for(int j=1;j<=top;j++) col[st[j]]=pos,id[st[j]]=ID;
			if(pos==2)
			{
				int k1=0,k2=0;
				for(int j=1;j<=top;j++)
				{
					if(!nxt[st[j]].size()) k1++;
					if(!lst[st[j]].size()) k2++;
				}
				if(k1==1&&k2==1)
					vis[ID]=1;
			}
		}
	}
	for(int i=1;i<=n;i++)
	{
		if(!to[i])
		{
			to[i]=1;
			for(int v:nxt[i]) to[i]+=getto(v);
		}
		if(!frm[i])
		{
			frm[i]=1;
			for(int v:lst[i]) frm[i]+=getfrm(v);
		}
	}
	for(int i=1;i<=n;i++)
	{
		if(vis[id[i]])
		{
			to[i]--,frm[i]--;
			if(!lst[i].size()) frm[i]=1;
			if(!nxt[i].size()) to[i]=1;
		}
	}
	for(int i=1;i<=n;i++)
	{
		ans[frm[i]]++;
		ans[n-to[i]+2]--;
	}
	for(int i=1;i<=n;i++)
	{
		ans[i]+=ans[i-1];
		cout<<ans[i]<<' '; 
	}
	cout<<'\n';
	pos=ID=0;
	for(int i=0;i<=n+1;i++)
	{
		ans[i]=0;
		col[i]=id[i]=frm[i]=to[i]=vis[i]=0;
		lst[i].clear();
		nxt[i].clear();
	}
}
int main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int T;
	cin>>T;
	while(T--) solve(); 
}
```

:::

---

