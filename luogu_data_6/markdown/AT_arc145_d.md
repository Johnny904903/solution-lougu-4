# AT_arc145_d [ARC145D] Non Arithmetic Progression Set

- 难度：省选/NOI−（difficulty=6）
- 标签：进制, 构造
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc145_d

## 题目描述

构造一个满足以下条件的整数集 $S$。可以证明在本题的数据范围内至少存在一个这样的集合 $S$。

- $S$ 恰有 $N$ 个元素。
- $S$ 的元素是在 $-10^7$ 和 $10^7$ 之间（包含边界）的互不相同的整数。
- $\sum\limits_{s\in S}s=M$。
- 对于 $S$ 中的任意三元组 $x,y,z(x<y<z)$ 满足 $y-x\ne z-y$。

## 输入格式

一行两个整数 $N,M(1\le N\le 10^4,\vert M\vert\le N\times 10^6)$。

## 输出格式

输出一行 $N$ 个整数 $s_1,s_2,\cdots,s_N$，为一种满足条件的 $S$ 的元素。

如果有多解，输出任意一种均可。

## 样例

### 样例输入 #1

```text
3 9
```

### 样例输出 #1

```text
1 2 6
```

### 样例输入 #2

```text
5 -15
```

### 样例输出 #2

```text
-15 -5 0 2 3
```

## 提示

**样例 1 解释**

有 $2-1\ne 6-2$ 和 $1+2+6=9$，所以此输出满足条件。有一些其他的解存在。

**样例 2 解释**

$M$ 可以是负数。

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：【进制角度构造不等式】ARC145D

- 作者：moonky128（UID 177000）
- 发布时间：2024-02-20 10:19
- 点赞：17
- 原文链接：https://www.luogu.com.cn/article/jn3dwhpi

感觉这题的构造真的很神奇。

别的题解都把正解构造方式讲得很清楚了，但无一例外都只摆出结论然后证明正确性而不讲推导过程，这对我这种做题极少的傻逼无疑是极其不友好且没有什么帮助的。

建议先看看其他人的题解，如果您看完之后认为他们所提出的构造结论是显然的，或者您是能一直记住这种构造方式，并在日后遇到这种题目时能独立思考出其构造方式的，那么我这篇题解很大概率就是在浪费您的时间。sto

我尽我所能把题目的推导过程以一个弱智（即我本人）的思考方式呈现出来。

------------
读完题之后发现四个条件串在一起毫无头绪，于是考虑推推第四个条件。

$$y-x\neq z-y(x<y<z)\Longrightarrow z+x\neq 2y$$

~~于是我们发现推完之后仍然毫无头绪。~~

我们可以试试考虑 $2y$ 有什么神奇性质。

容易想到 $2y$ 作为一个偶数在二进制下最后一位一定为 $0$。

考虑这个性质对构造 $z$ 和 $x$ 有什么帮助。

联合 $z$ 与 $x$ 一定不等的这一性质，我们很容易就能想到若在二进制下其中一个数最后一位为 $1$ 而另一个数最后一位为 $0$，那么我们一下子就能够使 $z,x,2y$ 满足 $z\neq x$，$z+x\neq 2y$。

但是此时我们又发现在二进制下继续进行性质推导是比较艰难的，上面的思考又启发我们去往进制的方向推导。

------------
因为暂时没有别的思考方向了，~~于是我们选择打完暴力就立马跑路，~~ 于是我们继续思考如何往进制方向考虑构造。

二进制不行我们就考虑三进制。

因为另外三个条件都没啥可推的，所以我们仍然先从第四个条件开始推导。

$$z+x\neq 2y$$

考虑三进制每一位上只有 $0,1,2$ 三种可能，我们发现同一位上 $1,2$ 相加可以构成 $0$，而 $0,1$ 相加不能构成 $2$，$0,2$ 相加不能构成 $1$。

这启发我们构造一种局面，使 $z,x$ 三进制下每一位都为 $0,1$，$2y$ 三进制下每一位都为 $2$（下文称为局面 $1$）；或 $z,x$ 每一位都为 $0,2$，$2y$ 每一位下都为 $1$（下文称为局面 $2$）。

不难证出，**仅仅构造出上述任意一个局面都并不能保证 $z+x\neq 2y$。**

考虑添加条件使上述构造局面可以满足 $z+x\neq 2y$。

------------
考虑局面 $1$。

联合条件 $2$，我们发现 $z$ 与 $x$ 在某一位上一定不相等，即它们相加得到的数字一定在某一位上为 $1$。

这就非常巧合地满足了 $z+x\neq 2y$ 的条件。

且一个数字每一位上都为 $0,1$，那么其乘二之后得到的数字每一位上一定为 $0,2$。

我们对 $2y$ 的限制由每一位下都为 $2$ 修改为每一位下都为 $0,2$ 并不会产生任何问题。

性质三的构造我们暂时还毫无头绪，于是我们先着眼于性质二。

考虑如何构造每一个数不相等且三进制下每一位都为 $0,1$。

这里可以使每一个数在数组的下标转换为二进制之后的形式看作三进制。（这部分可以看看代码去理解）

例如：

$$(4)_{10}=(100)_2\Longrightarrow (100)_3$$

上面的例子即数组中的第四个数暂时先构造为 $(100)_3$。

按这样的方式构造完一个大小为 $n$ 的数组之后我们的集合就已经满足了条件一、二、四了。

设整个集合的数字和为 $sum$，$\Delta=m-sum$。

易得一个性质，即集合内每个数加上一个相同的数并不会改变集合的性质一、二、四。

集合内每个数加上相同的数，$sum$ 加上的则为 $n$ 的倍数。

即 $\Delta$ 会减小 $n$ 的若干倍数。

想要 $\Delta=0$，只有使 $\Delta$ 一开始即为 $n$ 的若干倍数。

这个就很简单了，只要把集合内每个数三进制下的最后一位空出来，然后选择 $\Delta\bmod n$ 个数去加一即可。

易证得这样构造不会破坏性质一二四。

于是性质三的构造方案也就出来了。

done。

------------
这里补充一点点给我自己看的废话。（

如果做到这种题时不小心先推导到局面二了，记得要**在合理时间范围内**耐心地继续瞎搞，发现局面二走不通时要记得还有局面一，总之就是不要心态大溃烂就对了。

------------
```cpp
#include<bits/stdc++.h>
#define N 10004
#define K 14
#define int long long
using namespace std;
int n,m,a[N],sum;
signed main(){
    scanf("%lld%lld",&n,&m);
    for(int i=1;i<=n;++i){
        for(int j=0,ad=3;j<=K;++j,ad*=3)
            if(i&(1ll<<j)) a[i]+=ad;
        sum+=a[i];
    }
    int del=((m-sum)%n+n)%n;
    for(int i=1;i<=del;++i) ++a[i],++sum;
    int ad=(m-sum)/n;
    for(int i=1;i<=n;++i) printf("%lld ",a[i]+ad);
    return 0;
}
```

---

### 题解 2：[ARC145D] Non Arithmetic Progression Set

- 作者：james1BadCreeper（UID 187051）
- 发布时间：2022-11-09 00:48
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/krvfqfb5

upd: 感谢 [\@Delov](https://www.luogu.com.cn/user/277792) 的 Hack，现在已经更换为正确的构造方式，麻烦管理重审。

---

首先，$y-x\neq z-y$ 相当于 $x+z\neq 2y$。

我们先抛开和为 $M$ 的限制，考虑如何搞定最后那个不等的限制条件。   
这里先给出结论：将数写成三进制，当数的所有位都是 $0,1$ 时可以满足。   
为什么呢？考虑 $x+z=2y$，$y$ 乘上 $2$ 之后每一位都是 $0$ 或 $2$，而 $x$ 和 $z$ 必定有一位不一样（否则就相等了），加上之后肯定有一位是 $1$，必定不等于 $2y$。所以不等关系永远满足。

现在假定我们构造出来的集合可以表示为递增序列 $a$，然后进行下面对 $M$ 的限制的讨论。

假设我们的 $s$ 与 $M$ 的差为 $x$，整个序列如果同时加上或减去一个数，其性质仍然满足。那么我们可以通过这一点将差 $x$ 控制在 $0\sim n-1$ 内。我们将三进制位的最后一位留白（即最后一位不进行构造，留出来一个 $0$），然后选择任意 $x$ 个数加上 $1$ 即可，最后一位的改变并不会影响答案。


```cpp
#include <iostream>
#include <cstdio>
#include <algorithm>

using namespace std;
typedef long long i64;

int n, a[10005];
i64 m, s = 0;

int main(void) {
    cin >> n >> m;
    for (int p = 1; p <= n; ++p) {
        int x = 0, i = p * 2;
        for (int j = 0, z = 1; j < 16; ++j, z *= 3)
            if ((i >> j) & 1) x += z;
        a[p] = x; s += a[p];
    }
    int x = ((m - s) % n + n) % n;
    for (int i = 1; i <= x; ++i) ++a[i], ++s;
    i64 buf = (m - s) / n; s = 0;
    for (int i = 1; i <= n; ++i) printf("%d ", a[i] + buf);
    putchar('\n');
    return 0;
}
```

---

### 题解 3：题解：AT_arc145_d [ARC145D] Non Arithmetic Progression Set

- 作者：wangtairan114（UID 1023189）
- 发布时间：2025-07-25 16:13
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/2lh2s9wx

[洛谷传送门](https://www.luogu.com.cn/problem/AT_arc145_d)

[AT传送门](https://atcoder.jp/contests/arc145/tasks/arc145_d)
## 题意
题目要求构造一个长度为 $N$ 的数列 $S$，使得 $M=\sum_{i=1}^N S_i$，其中 $M$ 是一个给定的数。同时，$\forall 1\le i \le N$，满足 $-10^7\le S_i \le 10 ^7$，且 $\forall x,y,z \in S$，均满足 $x+z\not=2y$。

## 思路
我们从 $\forall x,y,z \in S$，$x+z\not=2y$ 入手。显然，$S$ 中的元素互不相等。在三进制下，仅由 $0$ 和 $1$ 构成的两个不相等的数相加的和里显然会有一位是 $1$。而一个仅由 $0$ 和 $1$ 构成的数的两倍不会包含 $1$。

因此，答案就很明显了。我们先构造 $N$ 个在三进制下仅由 $0$ 和 $1$ 构成的数，再在这个基础上调整。具体地，数列整体加减一个数不影响其正确性。在整体加减的调整下，数列之和与答案至多相差 $N-1$。

剩下的数怎么加上呢？我们一开始构造数列时，把最低位全部构成 $0$，最后把前几个数加一即可。

时间复杂度 $O(N\log N)$。
## 代码
```
#include <bits/stdc++.h>
using namespace std;
#define INF 0x3f3f3f3f3f3f3f3fll
#define IINF 0x3f3f3f3f
#define DINF 10000000
#define ll long long
#define sc scanf
#define pr printf
#define v1 first
#define v2 second
#define lowbit(x) ((x)&(-x))
const int N=1e4+5;
ll a[N];
int main() {
    int n;
    ll m;
    cin>> n >> m;
    ll sum=0;
    for (int i= 1; i <= n; i++) {
        for (int j=0,po=3; (1<<j)<=i; j++,po=po*3) {
            if (i&(1<<j))
                a[i]+=po;
        }
        sum+=a[i];
    }
    ll res=((m-sum)%n+n)%n;
    for (int i=1; i <= res; i++)
        a[i]++;
    sum+=res;
    ll del=(m-sum)/n;
    for (int i=1; i <= n; i++)
        pr("%lld ",a[i]+del);
    return 0;
}
```

---

### 题解 4：ARC145D Non Arithmetic Progression Set 题解

- 作者：Nathaly（UID 225625）
- 发布时间：2023-04-14 23:10
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ft2k70s7

## 题解

先不考虑那个和为 $M$ 的限制，只需要构造出来一个大小为 $N-1$ 的不含等差数列的集合。考虑随机化，每次随机一个 $[-10^7,10^7]$ 间的数尝试插入集合，时间复杂度 $O(N^2)$。

最后，设 $x=M-\sum_{i\in S} i$，我们需要检查 $x$ 是否能插入到集合里。如果不能插入的话整个就寄了，需要重新随机，显然不行。

但可以打表。预先随机出来一个大小为 $17000$ 的合法集合 $S$。每次，我们在这个集合里选择 $N$ 个数作为当前集合。维护当前选择的集合内所有数的和 $s$，如果 $s<M$ 那么在 $S\cap [0,\infty)$ 中随机，否则在 $S\cap (-\infty,0]$ 中随机。这样能保证最后需要插入的 $x$ 一定在 $[-10^7,10^7]$ 范围内，而且我们可以 $O(N)$ 地检查 $x$ 能否插入。这样做一轮是 $O(N)$ 的，有足够的时间随机很多轮。

代码长度 144KB，感谢 AtCoder 宽松的代码长度限制。

## 代码

省略了打表部分。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define For(Ti,Ta,Tb) for(int Ti=(Ta);Ti<=(Tb);++Ti)
#define Dec(Ti,Ta,Tb) for(int Ti=(Ta);Ti>=(Tb);--Ti)
#define Debug(...) fprintf(stderr,__VA_ARGS__)
#define range(Tx) begin(Tx),end(Tx)
using ll = long long;
mt19937 eng(chrono::system_clock::now().time_since_epoch().count());
template<typename T> T Rand(const T& _l, const T& _r) { return uniform_int_distribution<T>(_l, _r)(eng); }
int arr[]{ 打表 };
const int N = 1e4 + 5, V = 1e7 + 5;
int n; ll m, ans[N];
bool can[V * 2], vis[V * 2];
int main() {
    ios::sync_with_stdio(false), cin.tie(nullptr);
    cin >> n >> m;
    int len = size(arr) - 1;
    For(i, 1, len) can[arr[i] + V] = 1;
    while (1) {
        ll s = 0;
        For(i, 1, n - 1) {
            int x;
            if (s <= m) do x = arr[Rand(1, len)]; while (!can[x + V] || x < 0);
            else do x = arr[Rand(1, len)]; while (!can[x + V] || x > 0);
            ans[i] = x, s += x, can[x + V] = 0;
        }
        For(i, 1, n - 1) can[ans[i] + V] = 1;
        if (abs(m - s) > int(1e7)) continue;
        ll x = m - s;
        bool flg = 1;
        For(i, 1, n - 1) vis[ans[i] + V] = 1;
        For(i, 1, n - 1) {
            if (abs(2 * ans[i] - x) <= int(1e7) && vis[2 * ans[i] - x + V]) { flg = 0; break; }
            if (abs(2 * x - ans[i]) <= int(1e7) && vis[2 * x - ans[i] + V]) { flg = 0; break; }
        }
        if (flg) {
            ans[n] = m - s;
            For(i, 1, n) cout << ans[i] << " \n"[i == n];
            return 0;
        }
        For(i, 1, n - 1) vis[ans[i] + V] = 0;
    }
    return 0;
}
```

---

### 题解 5：AT_arc145_d [ARC145D] Non Arithmetic Progression Set 题解

- 作者：Suffix_Sum（UID 326797）
- 发布时间：2026-05-29 17:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/o7dog8mi

感觉题解区做法太同质化了，我来讲一个乱搞做法。

考虑没有既不限制个数也不限制和的情况，从小到大选数，如果这个数能选就把其选入答案集合，如果不能选就跳过，最后差不多能跑出来 $7\times10^4$ 个数，这会给我们一种答案很宽松的感觉，我们只需要按照这么选数，就算有若干限制也是很可能取到很多数的。

考虑原问题，下文里 $num$ 为元素个数，$sum$ 为和。不妨设 $m\ge0$，否则将所有输出的数翻转。显然我们只关心数与数之间的差，那么构造一个偏移量 $x$ 即可使得 $m\le n \le1000$。

我的思路是先凑出 $m$，再通过添加若干对相反数 $\{{x,-x}\}$ 以满足个数要求。

我们考虑先满足 $sum=m$，这样我们将 $m$ 二进制拆分，拆成 $\{2^{t_1},2^{t_2}...,2^{t_k}\}，(0\le t_1<t_2<...<t_k\le 10)$，特别的，当我们的 $num<k$ 时将 $m$ 拆成 $\{2^{t_1},2^{t_2},...,2^{t_{num-1}},m-(\sum_{i=1}^{i<num}2^{t_i} )\}$。

显然这二种情况都不会违反规则，而且第二种情况直接满足了题目要求。如上，我们构造出 $sum=m$ 的集合。

在构造出 $sum=m$ 的集合基础上，我们希望再加一些数 $\{x_1,x_2,x_3,...x_{(m-k)/2}\}$ 和他们的相反数 $\{-x_1,-x_2,-x_3,...,-x_{(m-k)/2}\}$，我们发现奇偶性是一个问题，我们需要缺少的个数是偶数。

若缺少的个数是奇数，我们将我们构造的 $sum=m$ 的集合变成 $\{2^{t_1},2^{t_2},...,2^{t_{k-2}},2^{t_{k-1}}+2^{t_k}\}$ 即可（事实上，合并任意两个数都是合法的），这样我们缺少的个数就变成了偶数。

那么我们只需要每次从小到大枚举加入的 $x$，检查 $x$ 和 $-x$ 能否同时加入，如果能同时加入就将其同时加入，最后就可以得到答案。

最后得到的答案在官方数据下绝对值 $\le 4.2\times 10^6$，我大概地测了一下比很多做法都优秀，不知道能不能卡。

时间复杂度 $O(V+n^2)$。

代码：

```cpp
#include<bits/stdc++.h>
#define ll long long
using namespace std;
const int N=2e7+5,V=1e7;
int FLAG,PLUS=0;
int n;ll m;
int vis[N];
int ans[N],cnt;
void cover(int x){
	if(x<-V||x>V)return;
	vis[x+V]=1;
}
void chk(int x,int y){
	cover(2*x-y);
	cover(2*y-x);
	if((x+y)%2==0)cover((x+y)/2);
}
int get(int x){
	if(x<-V||x>V)return 0;
	return vis[x+V];
}
void write(){
	for(int i=1;i<=cnt;i++){
		assert(abs(FLAG*(ans[i]+PLUS))<=4200000);
		cout<<FLAG*(ans[i]+PLUS)<<" ";
	}
	exit(0);
}
int main(){
	cin>>n>>m;
	FLAG=1;
	if(m<0)FLAG=-1,m=-m;
	PLUS=m/n;m%=n;
	if(m==0)PLUS--,m=n;
	for(int i=20;i>=0;i--){
		if(m&(1<<i))ans[++cnt]=(1<<i),m-=(1<<i);
		if(cnt==n){
			ans[1]+=m;
			break;
		}
	}
	if(cnt==n)write();
	if((n-cnt)%2==1){
		cnt--;
		ans[cnt]+=ans[cnt+1];
	}
	for(int i=1;i<=cnt;i++)for(int j=i;j<=cnt;j++)chk(ans[i],ans[j]);
	for(int i=1;i<=V;i++){
		if(!get(i)&&!get(-i)){
			if(get(3*i))continue;
			ans[++cnt]=i;ans[++cnt]=-i;
			for(int j:{cnt,cnt-1})for(int i=1;i<=cnt;i++)chk(ans[i],ans[j]);
		}
		if(cnt==n)break;
	}
	write();
	return 0;
}

```

---

### 题解 6：AT_arc145_d 题解

- 作者：wangzeqin2008（UID 676839）
- 发布时间：2025-06-10 23:43
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/6ysamkl4

# 题目大意

给定 $n,m$，构造一个集合 S，满足：

1. 有 $n$ 个不同的整数
2. 值域 $[-10^7,10^7]$
3. 元素的和 $=m$
4. $\forall x,y,z\in S,x<y<z,$ 有 $z-y\ne y-x $

$n\le 10^4$。

# solution

为简便，称上述 4 个限制为限制一、限制二、限制三、限制四。

一道题的突破口，一定是这题与众不同的点。   
这题与众不同的点，显然是**限制四**。由此入手。


## 限制四

$z-y\ne y-x $ 变形为 $x+z\ne 2\times y$。

看到这个形式，第一反应想到的是小学奥数题：    
有重量为 $1,2,\cdots$ 的砝码，如何尽量优选砝码，在这些砝码不能被其他选中的砝码表示出来的前提下，能称出所有重量？

答案是：按照二进制来选，选重量为 $1,2,4,8,\cdots$ 的砝码。

受这个思想的启发，尝试在二进制上分析。     

例如，$a_2=a_1+1,a_3=a_2+2,a_4=a_3+4,\cdots$。    

这样是可以满足限制四，但是显然限制二满足不了，而且限制三应该也满足不了。

但是，这依然启发我们可以在低进制下考虑。二进制不行，就考虑三进制。

三进制下，0 的两倍是 0 ，1 的两倍是 2。

若 S 中所有元素的三进制都只含有 0,1。   
那么，$2\times y$ 的三进制只含有 0,2。    
假设 $x+z=2\times y$，$2\times y$ 三进制中的 0 只能由 $0+0$ 得到，$2\times y$ 三进制中的 2 只能由 $1+1$ 得到。    
这就意味着，如果假设成立，$x=z$。    
而这和限制一矛盾。

也就是说，在 S 的所有元素的三进制都只含有 0,1 的情况下，只要满足限制一，就能满足限制四。

## 限制一 

$n$ 个数的三进制只有 0,1，我们可以把 $1\sim n$ 的二进制表示看成三进制，求值。   

这样就满足了限制一。

## 限制三

可以注意到，当 S 中每个元素同时加 / 减一个数，限制四和限制一都不会冲突。

所以，我们可以通过增加偏移量的方式，让 S 的元素和尽量接近 $m$。

假设加上合理的偏移量后，S 的元素和与 $m$ 的差为 $d (0\le d<n) $。

那这剩下的 $d$ 要怎么满足呢？

一个处理办法是：**在调整偏移量之前**，即将 $1\sim n$ 的二进制看成三进制，求出最初的 S 的时候，将每个元素的三进制向左平移一位（即 $\times 3$）。    
这样每个数的三进制的末尾会多出一个 0 ，我们选择其中 $d$ 个，填上 1 ，即可。    
这样做限制一仍然满足（每个数仍然不同），限制四仍然满足（偏移前 S 中每个元素的三进制还是只有 0,1）

在调整偏移量之前做这个操作的原因是：调整偏移量前，才有 S 中元素的三进制全是 0,1；而如果在调整偏移量之后做这个操作，此时 S 中元素的三进制不一定全是 0,1 了，限制四可能冲突。

填完之后，再做偏移，就能满足限制三。   

因为这时候 $d$ 已经处理过了，偏移后的元素和应该直接 $=m$，所以偏移量就是当前元素和与 $m$ 的差再除以 $n$，即 $\dfrac{m-sum}{n}$。

## 限制二

这个值域限制其实有点招笑。

程序跑完就能发现，输出的数的绝对值不会超过 7 位数，就 ok 了。



# code

```cpp
#include <bits/stdc++.h>
using namespace std;

#define x first
#define y second

typedef long long ll;
typedef pair<int,int> PII;

ll read() {
	ll n=0,f=1;
	char ch=getchar();
	while(ch<'0' || ch>'9') {
		if(ch=='-') f=-1;
		ch=getchar();
	}
	while(ch>='0' && ch<='9') {
		n=(n<<1)+(n<<3)+ch-'0';
		ch=getchar();
	}
	return f==1?n:-n;
}

void write(ll x) {
	if(x<0) {
		putchar('-');
		x=-x;
	}
	if(x>9) write(x/10);
	putchar((x%10)+'0');
}

//========================================================//

const int N=1e4+7,K=15;

ll n,m;
ll a[N];

//========================================================//

void input() {
	n=read(),m=read();
}

void work() {
	ll sum=0;
	for(int i=1;i<=n;i++) {
		for(int j=0,v=1;j<K;j++,v*=3) {
			if(i&(1<<j)) a[i]+=v;
		}
		a[i]*=3;
		sum+=a[i];
	}
	ll rest=((m-sum)%n+n)%n;
	for(int i=1;i<=rest;i++) {
		a[i]++;
		sum++;
	}
	ll del=(m-sum)/n;
	for(int i=1;i<=n;i++) 
		a[i]+=del;
	for(int i=1;i<=n;i++) 
		write(a[i]),putchar(' ');
}

int main() {
	input();
	work();
	return 0;
}
```

---

### 题解 7：[ARC145D] Non Arithmetic Progression Set 题解

- 作者：Brigittel（UID 176843）
- 发布时间：2023-01-19 23:17
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/flxv66qr

## Description

[link](https://www.luogu.com.cn/problem/AT_arc145_d)

## Solution

先不管和为 $m$ 的约束，只考虑第四个条件。

那么条件可以转化为 $2y\neq x+z$，考虑三进制构造。

假设每个数的三进制的每一位都是 $0$ 或 $1$，那么如果 $2y=x+z$，就意味着 $x$ 和 $z$ 的每一位都相等，则 $x=z$。与题意矛盾。

所以只要构造 $n$ 个互不相同的且三进制每一位都是 $0$ 或 $1$ 的数就可以满足第四个条件。

然后考虑一件事情：这 $n$ 个数同时加上同一个数仍能满足约束，所以可以把这 $n$ 个数加上同一个数使得它们的和最接近 $m$。

那么这时候和与 $m$ 的差不会超过 $n$，所以可以先让每一个数最后一位填上一个 $0$，先补 $1$，使得它们的和与 $m$ 模 $n$ 同余，然后同时加上一个数即可。

时间复杂度：$O(n\log n)$。

## Code

```cpp
#include <bits/stdc++.h>

#define int long long

using namespace std;

const int kMaxN = 1e4 + 5;

int n, m;
long long sum;
int a[kMaxN];

void diao() {
  int cnt = ((m - sum) % n + n) % n;
  for (int i = 1; i <= cnt; ++i)
    ++a[i];
  sum += cnt;
  for (int i = 1; i <= n; ++i) {
    a[i] += (m - sum) / n;
    cout << a[i] << ' ';
  }
}

signed main() {
#ifdef ORZXKR
  freopen("in.txt", "r", stdin);
  freopen("out.txt", "w", stdout);
#endif
  ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
  cin >> n >> m;
  for (int i = 1; i <= n; ++i) {
    int s = i * 2;
    for (int j = 0, x = 1; j <= 20; ++j, x *= 3)
      if (s >> j & 1)
        a[i] += x;
    sum += a[i];
  }
  diao();
  return 0;
}
```

~~感觉这种神奇的进制构造方式只能靠做题来积累。~~

---

### 题解 8：ARC145D题解

- 作者：Delov（UID 277792）
- 发布时间：2023-01-04 21:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/wttj7ap9

先抛开和为 $M$ 的限制不谈，我们考虑如何构造出一个不出现 $y-x=z-y$ 的集合。

先移项，得到 $x+z=2y$，一个~~神秘的~~观察：**三进制**

我们考虑选出的数的三进制表示，如果只选择三进制表示下各位上只有 $0$ 和 $1$ 的数，那么一定可以符合要求。因为 $x,y$ 至少有一位不同，$x+y$ 的三进制表示中一定会出现 $1$，而 $2y$ 的三进制表示中只有 $2$。

在值域的限制下，能选出的数的总数大于 $10^4$，于是我们暂时完成了这一步构造。

再考虑如何满足和为 $M$ 的限制。令当前构造出的集合的数的和为 $sum$，$diff=M-sum$，若 $n \mid diff$，则我们可以将差值均摊到每个数上，此时仍不会出现 $x+z=2y$ 的情况，因为两侧的增量相同，仍然不会相等。

当 $n \nmid diff$ 时，我们可以将 $diff$ 补齐到 $n$ 的倍数再均摊下去。做法很妙，通过修改一下第一步构造集合的操作，我们强制选出的数的第 $0$ 位为 $0$，这样每个数都可以在满足限制的条件下再增加 $1$，于是我们只需要给 $diff \bmod n$ 个数加一即可。

---

### 题解 9：题解：AT_arc145_d [ARC145D] Non Arithmetic Progression Set

- 作者：chenhouyuan（UID 671756）
- 发布时间：2025-07-25 11:58
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/mcusic3x

题意：给出 $4$ 个限制，构造合法集合。

注意到第 $4$ 个限制比较强，考虑从它入手。先将其转化为 $x+z\ne2y$ 的形式。由限制 $2$，$x$ 和 $z$ 在二进制中必有一位不同，即一个为 $0$，另一个为 $1$。但是由于进位的存在，我们并不好快速的确定 $x+z$ 上这一位的数字，怎么办呢？改成三进制就没有这个问题了。现在，以第五个数为例，其暂时是 $(101)_3$。这样，$x+z$ 的三进制中至少有一个 $1$，而 $2y$ 的三进制中只有 $0$ 和 $2$。至此，我们按上述方式生成 $n$ 个数就能满足限制一、二、四了。

接着考虑限制三。注意到给上述生成的每个数加上或减去同一个数仍满足限制一、二、四，因此我们可以将 $\sum_{s\in S}s$ 和 $M$ 的差缩小至 $0$ 到 $n-1$。剩下的这部分我们考虑将原先集合的每一元素先乘 $3$，这样在三进制下就能空出一位，我们在这位上选若干个数填 $1$ 后仍满足限制一、二、四，因为每个数的三进制中仍只有 $0$ 和 $1$。注意：$\sum_{s\in S}s$ 是乘过 $3$ 的。
##### AC Code
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll N=1e4+5;
ll n,m,a[N],s;
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>m;
	for(ll i=1;i<=n;i++){
		ll b=1;
		for(ll j=0;j<15;j++){
			if((i>>j)&1){
				a[i]+=b;
			}
			b*=3;
		}
		a[i]*=3;
		s+=a[i];
	}
	ll tmp=((m-s)%n+n)%n;
	for(ll i=1;i<=tmp;i++)a[i]++;
	s+=tmp;
	tmp=(m-s)/n;
	for(ll i=1;i<=n;i++){
		cout<<a[i]+tmp<<' ';
	}
	return 0;
}
```

---

### 题解 10：题解：AT_arc145_d [ARC145D] Non Arithmetic Progression Set

- 作者：bamboo12345（UID 369181）
- 发布时间：2025-07-25 18:49
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/flbwpyac

题意：很简单了，不再赘述。

做法：

一般来说，跟和/差有关的限制可以考虑进制之类的东西。

那么比较困难的是 $y-x\not = z-y$ 这个限制，我们换为 $x+z \not= 2y$。

二进制的数要构造起来相当困难，我们考虑用三进制构造，我们取所有每一位是 0/1 的三进制数来构造就可以了，显然 $2y$ 中都是 2，但是 $x+z$ 不可能每一位都是 2，那么就满足了这个条件。

那么我们现在怎么构造和相等呢？

我们考虑我们所有数整体增加或减小是不会影响上面那个差的限制的，所以我们考虑先整体改再微调。

那么还会剩下一些，但是我们直接修会出问题，有的 1 会变成 2，这样就破坏了限制。

所以我们考虑所有数乘上 3，使得所有数最后一位都是 0，这样就不会破坏兴致了。

最后检验一下，极限情况都是符合限制的。

给出代码：

```
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int maxn = 1e4 + 5;
int n, m, id[maxn], pw[maxn];
signed main() {
	cin >> n >> m;
	pw[0] = 1;
	for (int i = 1; i <= 20; i++)
		pw[i] = pw[i - 1] * 3;
	for (int i = 1; i <= n; i++) {
		for (int j = 20; j >= 0; j--)
			if((i >> j) & 1)
				id[i] += pw[j];
		id[i] = id[i] * 3;
	}
	int s = 0;
	for (int i = 1; i <= n; i++)
		s += id[i];
//	cout << s << endl;
	int t = (m - s) / n; s += n * t; m -= s;
	if(m < 0) {
		t--, m += n;
	}
	for (int i = 1; i <= n; i++)
		id[i] += t;
	for (int i = n - m + 1; i <= n; i++)
		id[i]++;
	for (int i = 1; i <= n; i++)
		cout << id[i] << " ";
	cout << endl;
	return 0;
}
```

---

### 题解 11：题解：AT_arc145_d [ARC145D] Non Arithmetic Progression Set

- 作者：WrongAnswer_90（UID 134510）
- 发布时间：2024-04-25 11:19
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/bx1ylhal

# [My Blogs](https://www.cnblogs.com/WrongAnswer90/p/18157231)

### [[ARC145D] Non Arithmetic Progression Set](https://www.luogu.com.cn/problem/AT_arc145_d)

考虑三进制，如果只选只有 $01$ 的数就一定合法。

然后可以考虑平移，即每个数同时 $\pm C$。如果原序列合法，经过该操作之后一定仍然合法。所以只需要构造一个序列，使得和 $\bmod\;n$ 意义下和 $m$ 同余。

暴力选取最小的 $n-1$ 个合法三进制数，接下来补一个非常大的数，使得 $sum$ 同余 $m$，打表可以发现第 $9999$ 个合法的数是 $1.7\times 10^6$ 左右，所以补的数如果接近上界就不会出现不合法的情况。

最后再算一下差值，通过平移把 $sum$ 变成 $m$。

```cpp
int n,m,len,sum,a[10010];
inline void mian()
{
	read(n,m);
	int sum=0;
	for(int i=0;n-1;++i)
	{
		int x=i,fl=1;
		while(x)fl&=(x%3!=2),x/=3;
		if(!fl)continue;
		a[++len]=i,sum+=i;
		if(len==n-1)break;
	}
	int ned=((m-sum)%n+n)%n;
	ned+=(9000000-ned)/n*n,a[n]=ned,sum+=ned,assert(sum%n==(m%n+n)%n);
	int delta=(sum-m)/n;
	for(int i=1;i<=n;++i)a[i]-=delta,write(a[i]);
}
```

---

### 题解 12：题解：AT_arc145_d [ARC145D] Non Arithmetic Progression Set

- 作者：Starry_Ocean（UID 732893）
- 发布时间：2024-10-02 12:08
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/s8cqaq2o

### 题意简化

构造一个含有 $n$ 个元素的集合，使得该集合中所有的元素之和等于 $m$ 且两两不同。对于集合中任意满足 $x < y < z$ 的三个元素，有关系 $x + z \ne 2y$ 。

### 思路
简单打表容易发现，把所有的数都转换为三进制，当所有的位都为 0 或 1 时则满足不等条件。那么代码就很快写出来了。

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
ll n,m,s=0,a[10006];
int main(){
	cin>>n>>m;
	for(ll i = 1;i <= n;++i){//枚举n个位置 
		for(ll j = 0,d=3;j <= 14;++j,d*=3){//三进制 
			if(i&(ll)pow(2,j)) a[i]+=d;
		}
		s+=a[i];
	}
	ll k = ((m-s)%n+n)%n;
	for(ll i = 1;i <= k;++i) a[i]++;
	s+=k;
	ll kk=(m-s)/n;
	for(ll i = 1;i <= n;++i){
		cout << a[i]+kk << " ";
	}
	return 0;
} 
```

---

