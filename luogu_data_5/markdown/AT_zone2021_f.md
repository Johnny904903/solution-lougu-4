# AT_zone2021_f 出会いと別れ

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_zone2021_f

## 题目描述

你打算作为一家初创公司的新产品，构建能够在所有行星之间自由往返的“跃迁门”。  
共有 $N$ 个行星，编号为 $0$ 到 $N-1$。这里存在一个整数 $n$，使得 $N=2^n$。为了能在这些行星之间高速移动，你需要建立 $N-1$ 个跃迁门，每个门可以让两颗行星之间瞬间移动，并希望通过这些门让所有行星之间都能互相到达。然而，行星之间存在“相性”，对于相性不好的行星对，无法建立跃迁门。  
具体来说，相性不好的行星对由数列 $A=(A_1,A_2,\dots,A_M)$ 给出。若存在某个整数 $i$，使得 $a\ \mathrm{xor}\ b = A_i$，则且仅当此时，不能在行星 $a$ 和行星 $b$ 之间建立跃迁门。  
请判断是否可以构建一个让所有行星间都能互相到达的跃迁门网络。如果可以，请给出 $N-1$ 个跃迁门的建立方式。

$\mathrm{xor}$ 是指整数 $a,b$ 的按位异或运算 $a\ \mathrm{xor}\ b$，定义如下：

- $a\ \mathrm{xor}\ b$ 的二进制表示中，第 $2^k$ 位（$k\geq 0$）的数，如果 $a$ 和 $b$ 的二进制表示中该位只有一个为 $1$，则为 $1$，否则为 $0$。

例如，$3\ \mathrm{xor}\ 5 = 6$（二进制表示为：$011\ \mathrm{xor}\ 101 = 110$）。

## 输入格式

输入通过标准输入按以下格式给出。

> $N$ $M$ $A_1$ $A_2$ $\cdots$ $A_M$

## 输出格式

如果无法构建让所有行星间都能互相到达的跃迁门网络，输出 `-1`。

如果可以，请输出 $N-1$ 个跃迁门的建立方式，格式如下：

> $U_1$ $V_1$  
> $U_2$ $V_2$  
> $\vdots$  
> $U_{N-1}$ $V_{N-1}$

表示在行星 $U_i$ 和行星 $V_i$ 之间建立一个跃迁门。

## 样例

### 样例输入 #1

```text
4 1
3
```

### 样例输出 #1

```text
1 0
1 3
0 2
```

### 样例输入 #2

```text
8 0
```

### 样例输出 #2

```text
1 0
1 3
1 5
6 7
6 4
6 2
3 2
```

### 样例输入 #3

```text
8 7
1 2 3 4 5 6 7
```

### 样例输出 #3

```text
-1
```

## 提示

### 故事背景

当你爬上梯子进入 UFO 时，发现被捕的穆尔和一位面目狰狞的外星人正等着你。但更引人注目的是，那堆你熟悉的罐头堆积如山。没错，那绝对是 ZONe mad\_hacker ver.1.0.0。而且既然外星人也在喝 mad\_hacker，那他肯定也是在其他星球上努力“MADHACKING”的工程师，我确信无疑。像在技术交流会上第一次和陌生人搭话一样，我有些紧张地开口了。  
“……foo”  
外星人的眼睛立刻亮了起来。  
“……bar!”

“fizz!”“buzz!”  
黑客们的灵魂跨越星辰交汇在一起。我们一拍即合，彻夜畅谈各自星球的语言和编程范式。被外星人看中并当场招募，我成为了首位在银河系初创公司工作的地球人。再见了，地球。谢谢你，ZONe mad\_hacker。你好，宇宙！

### 约束条件

- 所有输入均为整数。
- 存在整数 $n$ 满足 $1 \leq n \leq 18$，且 $N=2^n$。
- $0 \leq M \leq N-1$。
- $0 < A_1 < A_2 < \dots < A_M < N$。

### 样例解释 1

由于 $1\ \mathrm{xor}\ 0 = 1$，$1\ \mathrm{xor}\ 3 = 2$，$0\ \mathrm{xor}\ 2 = 2$，因此可以建立跃迁门，并且通过 $N-1$ 个跃迁门可以让所有行星间互相到达，所以这是正确答案。其他正确输出也有很多种。

由 ChatGPT 4.1 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：AT_zone2021_f 题解

- 作者：Register_int（UID 406941）
- 发布时间：2023-12-31 12:10
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/7vk4wp20

先判断是否有解。不妨以 $0$ 为生成树的根。$0$ 与 $u$ 联通，当且仅当存在一条路径 $0\to u_1\to u_2\to\cdots\to u_k\to u$。也即 $0\oplus u_1,u_1\oplus u_2,\cdots,u_k\oplus u$。都不在 $A$ 内。容易发现这些数异或起来为 $u$，所以能得到 $0$ 与 $u$ 联通的充要条件：

- 存在一些不属于 $A$ 中的自然数，使得他们的异或和为 $u$。

暴力将不属于 $A$ 的数建线性基即可。若线性基能组成的数不满 $n$，则说明无解。

然后考虑如何构造答案。此时已经得到了线性基，而我们希望构造出一条链，而每次只改动一个二进制位来遍历所有点。容易想到格雷码，就做完了。

# AC 代码

```cpp
#include <bits/stdc++.h>

using namespace std;

typedef long long ll;

const int MAXN = 1 << 18;

int p[18], b[18], cnt; bool vis[MAXN];

inline 
void insert(int x) {
	for (int i = 17, k = x; ~i; i--) {
		if (~k >> i & 1) continue;
		if (!p[i]) { p[i] = k, b[i] = x, cnt++; break; } k ^= p[i];
	}
}

int n, m, u, v;

int main() {
	scanf("%d%d", &n, &m);
	for (int i = 1, x; i <= m; i++) scanf("%d", &x), vis[x] = 1;
	for (int i = 1; i < n; i++) if (!vis[i]) insert(i);
	if (cnt != __lg(n)) return puts("-1"), 0;
	for (int i = 1; i < n; i++) v = u ^ b[__lg(i & -i)], printf("%d %d\n", u, v), u = v;
}
```

---

### 题解 2：题解：AT_zone2021_f 出会いと別れ

- 作者：xie_lzh（UID 256970）
- 发布时间：2024-09-06 11:21
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/vyn80q59

给一个不要线性基的做法。

注意到一个结论，若对于一个不在 $A$ 中的数，它能连边，则它可以使连通块个数除以 $2$。

证明是简单的。

我们观察加边的过程，若我们已经加入了一些边，则现在已经有了一些连通块。若我们此时加入了边 $(a,b)$ 则我们发现对于一个之前考虑过的不在 $A$ 中的数 $x$，边 $(a\ \mathrm{xor}\ x,b\ \mathrm{xor}\ x)$ 没有意义，因为我们以及考虑过同个连通块的 $(a,b)$ 了。由此发现我们只需要对于每个连通块考虑一个点即可。

继续观察，我们发现联通块具有相似性。具体而言，若对于一个连通块，我们枚举到的不再 $A$ 中的 $x$ 可以使其连出一条边，则其他所有连通块均可连出一条边。

由此我们可以得出做法：枚举不在 $A$ 中的数，尝试加边，维护连通块，由于每次不能加边时可以直接判掉，能加边时连通块个数除以 $2$ 则枚举连通块的总复杂度时线性的。

整体复杂度为 $\Theta(n\times \alpha(n))$ 瓶颈在并查集。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=3e5+5;
int n,m,a[N],fa[N],cnt;
bool vis[N],rvis;
int find(int x){return fa[x]==x?x:fa[x]=find(fa[x]);}
#define pii pair<int,int>
pii ans[N];
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0); cout.tie(0);
    cin>>n>>m;
    for(int i=1;i<=m;i++) cin>>a[i],vis[a[i]]=1;
    vector<int> vec;
    // n=(1<<n);
    for(int i=0;i<n;i++) vec.push_back(i);
    iota(fa,fa+n,0);
    for(int i=1;i<n;i++)
    {
        if(!vis[i])
        {
            if(find(vec[0])==find(vec[0]^i)) continue;
            for(int p:vec)
            {
                if(find(p^i)!=find(p))
                    ans[++cnt]={p,p^i},fa[find(p^i)]=find(p);
            }
            for(int i=0;i<vec.size();i++)
            {
                if(find(vec[i])!=vec[i])
                {
                    swap(vec[i],vec.back());
                    vec.pop_back();
                    i--;
                }
            }
        }
    }
    if(vec.size()==1)
        for(int i=1;i<=cnt;i++)
            cout<<ans[i].first<<' '<<ans[i].second<<'\n';
    else cout<<"-1\n";
}

```

---

### 题解 3：zone2021F

- 作者：cosf（UID 516725）
- 发布时间：2024-01-02 19:58
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/trljqk0b

## [Zone2021F](https://www.luogu.com.cn/problem/AT_zone2021_f)

第一眼：不会。第二眼：线性基板子。

我们对 $\{1, 2, \dots, N\} - A$ 求一个线性基 $b_0, \dots, b_{n-1}$，并且记录 $b_0, \dots, b_{n-1}$ 分别是由什么数推出来的（$o_0, \dots, o_{n - 1}$）。

具体的，我们给线性基加数的函数是长这样：

```cpp
void add(int x)
{
    int ox = x;
    // ...
    b[i] = x;
    o[i] = ox;
    // ...
}
```

那么，如果有 $b_i$ 是空的，原图就连不成树。

反之，对于所有 $0 \lt i \le N$，假设 $i$ 的最高位为第 $l_i$ 位，则让 $i$ 连向 $i \oplus o_{l_i}$。这样连一定是对的。

正确性证明（反证法）：假设 $i$ 由 $f_i = i\oplus o_{l_i}$ 异或 $o_{l_i}$ 得来（$o_{l_i}$ 不一定小于 $i$）。若 $f_i$ 又由 $i$ 异或得来，由线性基性质，有 $f_i$ 一定由 $i$ 异或 $o_{l_i}$ 得来，因为 $o_{l_i}$ 不可能表示为其他的 $o$ 的异或和。那么，有 $l_{f_i} = l_i$，即 $f_i$ 与 $i$ 位数相等。但 $l_{o_{l_i}}$ 显然不会小于 $l_i$，所以 $i \oplus o_{l_i}$ 的位数不可能为 $l_i$，即 $l_{f_i} \not= l_i$，矛盾。

## 代码

```cpp
#include <iostream>
using namespace std;

#define MAXN 20

int n, m;

int base[MAXN];
int ob[MAXN];

int l = 1;

void add(int x)
{
	int ox = x;
	for (int i = l - 1; ~i; i--)
	{
		if ((x & (1 << i)))
		{
			if (!base[i])
			{
				base[i] = x;
				ob[i] = ox;
				return;
			}
			else
			{
				x ^= base[i];
			}
		}
	}
}

int query(int x)
{
	for (int i = l - 1; ~i; i--)
	{
		if ((x & (1 << i)))
		{
			return x ^ ob[i];
		}
	}
	return 114514;
}

bool aa[1 << MAXN];

int main()
{
	cin >> n >> m;
	while ((1 << l) < n)
	{
		l++;
	}
	for (int i = 1; i <= m; i++)
	{
		int a;
		cin >> a;
		aa[a] = true;
	}
	for (int i = 1; i < n; i++)
	{
		if (!aa[i])
		{
			add(i);
		}
	}
	for (int i = 0; i < l; i++)
	{
		if (!base[i])
		{
			cout << -1 << endl;
			return 0;
		}
	}
	for (int i = 1; i < n; i++)
	{
		cout << i << ' ' << query(i) << endl;
	}
	return 0;
}

```

---

### 题解 4：题解：AT_zone2021_f 出会いと別れ

- 作者：X_Acheron_X（UID 644563）
- 发布时间：2024-05-31 18:05
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4ouee6fr

**思路：线性基**

考虑枚举所有点的异或是不可行的，但是题目只需要判断和给出一组答案，显然考虑用线性基。

如果线性基无法满足从最高位到最低为都有可以异或的数，显然输出 $-1$。

考虑构造答案。

只需要记录所找的数的最大位上异或的数的原数，并将其异或即可。

**代码**

```cpp
#include<bits/stdc++.h>
using namespace std;
//线性基

#define N 19
const int maxn=1<<19;

int p[N];
int frm[maxn];
int a[maxn];
int cnt=0;

void add(int x){
	int orn=x;
	for(int i=N;~i;i--){
		if(x&(1<<i)){
			if(!p[i]){
				cnt++;
				p[i]=x;
				frm[i]=orn;
				return;
			}
			else x^=p[i];
		}
	}
}

int query(int x){
	for(int i=N;~i;i--){
		if(x&(1<<i)){
			return x^frm[i];
		}
	}
}

inline int read(){
	int r(0),w(1);char ch;
	while(ch=getchar(),ch>=58 || ch<=47)w=(ch=='-'?-1:1);r=(r<<3)+(r<<1)+ch-48;
	while(ch=getchar(),ch<=57 && ch>=48)r=(r<<3)+(r<<1)+ch-48;
	return r*w;
}

int main(){
	int n=read(),m=read();
	for(int i=1;i<=m;i++){int in=read();a[in]=1;}
	for(int i=0;i<n;i++)if(!a[i])add(i);
	if(cnt!=__lg(n)){cout<<"-1";return 0;}
	for(int i=1;i<n;i++)cout<<i<<" "<<query(i)<<'\n';
	return 0;
}
```

---

### 题解 5：题解：AT_zone2021_f 出会いと別れ

- 作者：wflhx2011（UID 759976）
- 发布时间：2024-03-28 14:38
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/d8s7wxwd

多个数异或，不难想到线性基，[模版](https://www.luogu.com.cn/problem/P3812)在这里。

[线性基性质及思路代码](https://www.cnblogs.com/ereoth/p/17535552.html)

线性基模版学会之后，这道题其实相当于板子题，首先，如果给定数列的线性基不能组成所有数，代表有的不能加入，一定无解。

否则，就在这个数和这个数为 $1$ 的最高位的原数连一条路。

赛时试了几组样例观察出来的，~~证明真的不会~~，去看
[这篇题解](https://www.luogu.com.cn/article/trljqk0b)吧。

代码就是这样：

```cpp
#include<bits/stdc++.h>
using namespace std;
long long a[1<<19],p[1<<19],pos[1<<19],cnt[1<<19],ans,n,m,x;
void ins(long long x) 
{
	long long k=x;
	for(int i=19;i>=0;i--) 
	{
		if(!(x&(1ll<<i))) 
			continue;
		if(!p[i])
		{
			p[i]=x;
			pos[i]=k;
			break;
		}
		x^=p[i];
	}
}
long long ch(long long x)
{
	for(int i=19;~i;i--)
		if(x&(1ll<<i))
			return x^pos[i];
}
int main()
{
	cin>>n>>m;
	for(int i=1;i<=m;i++)
	{
		cin>>a[i];
		cnt[a[i]]++;
	}
	for(int i=1;i<n;i++)
		if(!cnt[i])
			ins(i);
	for(int i=19;i>=0;i--)
		if((1<<i)<=n)
		{
			x=i;
			break;		
		}
	for(int i=0;i<x;i++)
		if(!p[i])
		{
			cout<<-1;
			return 0;
		}
	for(int i=1;i<n;i++)
		cout<<i<<" "<<ch(i)<<endl;
	return 0;
}
```

---

### 题解 6：AT_zone2021_f 题解

- 作者：Crazyouth（UID 766339）
- 发布时间：2024-01-05 12:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/w50zyhp6

## 分析

注意到本题与异或有关，并且涉及到关于很多个数的异或结果，想到线性基。把 $1\sim N$ 除 $a_i$ 之外的全部加入线性基，并且存下线性基 $p_i$ 的“原 $x$”$ori_i$，于是如果存在线性基没有值，输出 $-1$，因为这代表有岛连不上。否则输出它和它最大的位数上的原 $x$。

## AC Code
```cpp
#include <bits/stdc++.h>
using namespace std;
const int N=1<<19;
int cnt[N],p[N],ori[N];
void insert(int x)
{
	int tp=x;
	for(int i=19;~i;i--)
	{
		if(x&(1<<i))
		{
			if(!p[i])
			{
				p[i]=x;
				ori[i]=tp;
				return;
			}
			else x^=p[i];
		}
	}
}
int check(int x)
{
	for(int i=19;~i;i--)
	{
		if(x&(1<<i))
		{
			return x^ori[i];
		}
	}
}
int main()
{
	int n,m;
	cin>>n>>m;
	for(int i=1;i<=m;i++)
	{
		int x;
		cin>>x;
		cnt[x]++;
	}
	for(int i=1;i<n;i++) if(!cnt[i]) {insert(i);}
	int l;
	for(int i=19;~i;i--) if((1<<i)<=n)
	{
		l=i;
		break;
	}
	for(int i=0;i<l;i++) if(!p[i])
	{
		cout<<-1;
		return 0;
	}
	for(int i=1;i<n;i++) cout<<i<<' '<<check(i)<<endl;
	return 0;
}

---

### 题解 7：AT_zone2021_f 出会いと別れ

- 作者：251Sec（UID 363415）
- 发布时间：2023-12-31 12:03
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ohr270ty

首先令 $A \gets \complement_{U}A$，其中 $U = \{x \in \mathbb{Z}|0 \le x < N\}$。这样我们就得到了异或为哪些值的边是可以连的。那么显然地存在一种方案使得图连通当且仅当集合 $A$ 的秩为 $n$。这是容易 $O(Nn)$ 求的。

考虑如何构造方案，只要除了 $0$ 以外，每个点都往外连一条边且不存在环即可。考虑把每个数看成线性基的组合作为一个新的二进制数，例如若线性基集合为 $\{3,1\}$，则我们把二进制数 $10$ 看作 $11$，因为它等于 $1 \oplus 3$，二进制数 $11$ 则是 $10$，因为它等于 $3$。

这样转化之后，我们直接将每个数往它将转化后任何一位 $1$ 变成 $0$ 后的数的原数连边（这里代码实现选择了最高位），这样显然不存在环，因为所有边都是按转化后的值从大到小连的。

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
int n, m, lg;
bool v[263005];
int f[18], g[18];
int main() {
	scanf("%d%d", &n, &m), lg = __lg(n);
	for (int i = 1, w; i <= m; i++) scanf("%d", &w), v[w] = true;
	for (int i = 0; i < n; i++) {
		if (v[i]) continue;
		int w = i;
		for (int j = lg - 1; ~j; j--) {
			if (!(w >> j & 1)) continue;
			if (f[j]) w ^= f[j];
			else { f[j] = w, g[j] = i; break; } 
		}
	}
	for (int i = 0; i < lg; i++) if (!f[i]) return puts("-1"), 0;
	for (int i = 1; i < n; i++) printf("%d %d\n", i, i ^ g[__lg(i)]);
	return 0;
}
```

---

### 题解 8：AT ZONE2021 [F]题解

- 作者：Inexistented（UID 816411）
- 发布时间：2023-02-22 19:52
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/kn3sjz1p

## 题目意思

有 $N$ 个节点 ，从 $0$ 到 $N-1$ 编号。有 $M$ 个递增正整数 $A_i$ ，如果两个节点 $u$ ，$v$ 满足 $ u\ \mathrm{xor}\ v\ =\ a_i$ ，则这两个节点之间没有连边，否则就是有边。

判断这个无向图是否连通：

如果是，请给出一棵最小生成树。

如果不是，输出 $-1$ 。

## 解析

我们可以把构造出的一个树看出以 $0$ 为根节点的树 ， $ 0\ \mathrm{xor}\ i\ =\ i$ ，所以被异或出来的和要包含所有的 $0-i$ 这个路径。

所以，此线性基题的有解情况为 $[1,N)$ 满秩。

线性基里的数字可以凑出 $1\sim2^n-1$ 的所有数字，当然也可以凑出对应的原数。

最后保留那些边权为“原数”的边，剩下的图也仍然连通。

构造可以使用的方法很多，你可以使用并查集，也可以使用我~~作者偷懒，并不想搞个并查集，于是随便乱写~~的方法。

## 代码
```c
#include <bits/stdc++.h>
using namespace std;

int main()
{
	int i,j,n,m;
	
	cin>>n>>m;
	
	vector<int> a(m),b,c;
	
	for(auto && v:a)
	{
		cin>>v;
	} 
	
	for(i=0,j=0;i<n;i++)
	{
		while(j<m && a[j]<i)
		{
			j++;
		}
		
		if(j<m && a[j]==i)
		{
			j++;
			continue;
		}
		
		int v=i;
		
		for(auto && e:c)
		{
			v=min(v,v^e);
		}
		if(v)
		{
			b.push_back(i);
            c.push_back(v);
		}
	}
	
	if(__lg(n)!=b.size())
	{
		cout<<"-1"<<endl;
		return 0;
	}
	
	int XOR=0;
	
	for(i=1;i<n;i++)
	{
		cout<<XOR<<' ';
		
		XOR^=b[__lg(i&-i)];
		
		cout<<XOR<<'\n';
	}
}
```

总结：~~作者真的太蒻了，不仅CE还WA了~~还算较水的蓝题。

---

