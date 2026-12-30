# AT_abc441_g [ABC441G] Takoyaki and Flip

- 难度：提高+/省选−（difficulty=5）
- 标签：线段树, 平衡树, 分块
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc441_g

## 题目描述

有 $N$ 个盘子从左到右排成一条直线。我们将从左数的第 $i$ 个盘子（$1\le i\le N$）称为盘子 $i$。初始状态下，所有盘子均**正面朝上**，且每个盘子里都没有放章鱼烧。

请你处理总计 $Q$ 次的以下 $3$ 种类型的询问：
- **类型 $1$**：给定整数 $L,R,X$。对于满足 $i=L,L+1,\ldots,R$ 的所有盘子 $i$，若该盘子**正面朝上**，则在盘子 $i$ 中放入 $X$ 个章鱼烧。
- **类型 $2$**：给定整数 $L,R$。对于满足 $i=L,L+1,\ldots,R$ 的所有盘子 $i$，若该盘子里有**至少 $1$ 个**章鱼烧，则将盘子内的章鱼烧全部吃完；随后**翻转**这个盘子（正面朝上则翻为反面朝上，反之则翻为正面朝上）。
- **类型 $3$**：给定整数 $L,R$。输出盘子 $L, L+1, \dots, R$ 中，章鱼烧数量的**最大值**。

## 输入格式

输入数据按以下格式给出：
> $N$ $Q$
>
> $\mathrm{query}_1$
>
> $\mathrm{query}_2$
>
> $\vdots$
>
> $\mathrm{query}_Q$

其中 $\mathrm{query}_i$ 表示第 $i$ 次询问（$1\le i\le Q$），输入格式为以下两种之一：
> $t$ $L$ $R$ $X$

> $t$ $L$ $R$

两种格式分别对应：第 $i$ 次询问的类型为 $t$，附带的参数为 $L,R,X$ 或 $L,R$。**类型 $1$** 的询问采用前一种格式，其余类型的询问采用后一种格式。

## 输出格式

设**类型 $3$** 的查询总数为 $q$，请输出 $q$ 行答案。其中第 $i$ 行（$1\le i\le q$）对应第 $i$ 次**类型 $3$** 查询的结果。

## 样例

### 样例输入 #1

```text
6 6
1 3 5 4
3 2 3
1 1 6 2
2 3 4
3 1 6
3 2 3
```

### 样例输出 #1

```text
4
6
2
```

### 样例输入 #2

```text
2 8
1 1 2 1000000000
1 1 2 1000000000
2 2 2
1 1 2 1000000000
1 1 2 1000000000
1 1 2 1000000000
3 2 2
3 1 2
```

### 样例输出 #2

```text
0
5000000000
```

### 样例输入 #3

```text
24 30
1 11 24 4326
1 4 16 1149
1 14 20 2331
1 12 14 8930
1 22 23 6989
3 15 20
3 10 19
1 3 12 7988
1 18 23 8450
3 9 19
3 13 15
2 8 15
2 9 14
1 11 17 4062
1 6 15 1721
3 7 13
1 11 20 8541
1 8 10 3748
1 1 17 3252
2 9 23
2 1 23
3 2 22
1 5 23 7468
3 1 12
3 12 19
2 6 24
3 2 14
3 1 15
2 15 19
3 2 14
```

### 样例输出 #3

```text
7806
16736
22393
16736
10858
0
7468
7468
0
0
0
```

## 提示

### 样例 #1 解释
每次查询执行后，各个盘子的状态和章鱼烧数量如下表所示。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc441_g/c34e89e59075e52db4f956ca1d1c634b0b7110e4327a6c6e8d76db0e4f5b67bd.png)

处理第 $2$ 次询问时，盘子 $2$ 和盘子 $3$ 中章鱼烧数量较多的是盘子 $3$，因此第一行输出盘子 $3$ 中的章鱼烧数量 $4$。

处理第 $5$ 次询问时，盘子 $1$ 至盘子 $6$ 中章鱼烧数量最多的是盘子 $5$，因此第二行输出盘子 $5$ 中的章鱼烧数量 $6$。

处理第 $6$ 次询问时，盘子 $2$ 和盘子 $3$ 中章鱼烧数量较多的是盘子 $2$，因此第三行输出盘子 $2$ 中的章鱼烧数量 $2$。

### 样例 2 解释
请注意，**反面朝上**的盘子中**无法放入**任何章鱼烧。

同时请注意，答案可能会超过 $2^{32}$。

### 数据范围
- $1\le N\le 2\times 10^5$
- $1\le Q\le 2\times 10^5$
- 所有询问均满足 $1\le L\le R\le N$
- **类型 $1$** 询问满足 $1\le X\le 10^9$
- 输入数据保证至少存在 $1$ 次**类型 $3$** 询问
- 所有输入均为整数

## 题解（共 16 篇，已抓取 16 篇）

### 题解 1：AT_abc441_g 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2026-01-18 21:44
- 点赞：18
- 原文链接：https://www.luogu.com.cn/article/7ct7yogl

比嘎嘎喵还萌的线段树。

线段树板子题喵，我赛时怎么没想出来。

嘎嘎喵你妄想症犯了吧，还想 AK ABC？？这等好事轮得上你？？

但是这题是真不难喵。

瞧瞧瞧瞧我的预言多准呐，$575$ 的 G 就没一个难东西！（

---

区间操作考虑线段树。

根据题目操作的性质，提炼后发现对于线段树上的每个节点，我们只需要维护区间最大值 $mx$（也就是该区间内盘子上放的最大章鱼烧个数）以及区间内面朝上盘子个数 $cnt$ 即可。

分析操作，发现有区间加、区间翻转和区间清空两种操作，故开三个 `lazy tag` 懒标记来一一维护。在这里，我将区间加懒标记数组定义为 $ysum$，区间翻转懒标记数组定义为 $yxor$，区间清空懒标记数组定义为 $yclr$。注意到后两种懒标记数组其实是只有 $0$ 和 $1$ 两种值的。

一步步拆解线段树步骤。

首先看看简单的 `push_up` 函数，$mx$ 只需要对左右两儿子值取 $\max$，$cnt$ 则直接加和即可。

```cpp
void push_up(int u){
    t[u].mx=max(t[ls(u)].mx,t[rs(u)].mx);
    t[u].cnt=t[ls(u)].cnt+t[rs(u)].cnt;return;
}
```

然后是建树过程，最初的叶子结点 $mx=0$ 且 $cnt=1$。

```cpp
void build(int u,int l,int r){
    if(l==r){t[u]={0,1};return;}
    int mid=(l+r)>>1;
    build(ls(u),l,mid);
    build(rs(u),mid+1,r);
    push_up(u);return;
}
```

接着来考虑更新。如果要对线段树上某个节点涵盖的区间做区间加 $k$ 操作，只需要让 $mx \gets mx+k$ 并记录下懒标记 $ysum$ 即可。

```cpp
void upd_sum(int u,LL k){
    if(!t[u].cnt)return;
    t[u].mx+=k,ysum[u]+=k;return;
}//注意到并不需要传参 u 对应的区间的 l 和 r
```

如果要对线段树上某个节点涵盖的区间做翻转操作，需要将区间 $mx$ 置为 $0$，$cnt \gets (r-l+1) - cnt$，还得更新懒标记 $yxor$ 以及清零 $ysum$。

```cpp
void upd_xor(int u,int l,int r){
    t[u].mx=0,t[u].cnt=(r-l+1)-t[u].cnt;
    yxor[u]^=1,ysum[u]=0;return;
}
```

如果要对线段树上某个节点涵盖的区间做清空操作，也要将区间 $mx$ 弄成 $0$，清零 $ysum$，以及更新对应的 $yclr$ 值。

```cpp
void upd_clr(int u){
    t[u].mx=0,ysum[u]=0;
    yclr[u]=1;return;
}
```

接下来就可以考虑 `push_down` 函数的实现了，只需要一一判断是否存在上面几种懒标记，存在就对应去左右俩儿子更新，更新完成之后清零当前的即可。

```cpp
void push_down(int u,int l,int r){
    int mid=(l+r)>>1;
    if(yclr[u])upd_clr(ls(u)),upd_clr(rs(u)),yclr[u]=0;
    if(yxor[u])upd_xor(ls(u),l,mid),upd_xor(rs(u),mid+1,r),yxor[u]=0;
    if(ysum[u])upd_sum(ls(u),ysum[u]),upd_sum(rs(u),ysum[u]),ysum[u]=0;return;
}
```

接下来就是核心的修改函数。有两个修改函数，第一个修改函数是区间加。很简单，若当前区间完全被需要修改的区间所涵盖，那么直接调用 `upd_sum` 函数即可，否则先 `push_down` 然后遍历左右儿子再 `push_up` 即可。基本都是常规操作。

```cpp
void change_sum(int u,int l,int r,int L,int R,LL k){
    if(!t[u].cnt)return;
    if(R<l||r<L)return;
    if(L<=l&&r<=R){upd_sum(u,k);return;}
    int mid=(l+r)>>1;push_down(u,l,r);
    change_sum(ls(u),l,mid,L,R,k);
    change_sum(rs(u),mid+1,r,L,R,k);
    push_up(u);return;
}
```

第二个修改函数是区间翻转，这个更简单了，套路依然一样，只是当前区间被完全涵盖时需要先清空再翻转，分别调用 `upd_clr` 和 `upd_xor` 函数即可。

```cpp
void change_xor(int u,int l,int r,int L,int R){
    if(R<l||r<L)return;
    if(L<=l&&r<=R){upd_clr(u);upd_xor(u,l,r);return;}
    int mid=(l+r)>>1;push_down(u,l,r);
    change_xor(ls(u),l,mid,L,R);
    change_xor(rs(u),mid+1,r,L,R);
    push_up(u);return;
}
```

最后就只剩个查询区间最大值操作啦，好办，根据我们维护的 $mx$ 值常规取即可。

```cpp
LL query(int u,int l,int r,int L,int R){
    if(R<l||r<L)return 0;
    if(L<=l&&r<=R)return t[u].mx;
    int mid=(l+r)>>1;
    LL res=0;push_down(u,l,r);
    res=max(res,query(ls(u),l,mid,L,R));
    res=max(res,query(rs(u),mid+1,r,L,R));
    return res;
}
```

最后就是主函数部分了，我们只需要在三种操作下分别调用 `change_sum`、`change_xor` 和 `query` 函数就结束啦。

```cpp
int main(){
    n=read(),Q=read();build(1,1,n);
    while(Q--){
        int opt=read();
        if(opt==1){
            int l=read(),r=read();LL k=read();
            change_sum(1,1,n,l,r,k);
        }else if(opt==2){
            int l=read(),r=read();
            change_xor(1,1,n,l,r);
        }else{
            int l=read(),r=read();
            cout<<query(1,1,n,l,r)<<"\n";
        }
    }
    return 0;
}
```

完整代码想必大家都不需要了吧，核心代码全都在上面零零散散给完了，留个[提交记录](https://atcoder.jp/contests/abc441/submissions/72581139)供参考。哦对了线段树记得开 $4$ 倍空间喔！

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 2：题解：AT_abc441_g [ABC441G] Takoyaki and Flip

- 作者：anll（UID 1022837）
- 发布时间：2026-01-20 10:23
- 点赞：15
- 原文链接：https://www.luogu.com.cn/article/dd29ajwg

分块做法，赛时没调出来。

对于每个位置，维护：

- 当前位置章鱼烧的个数 $ct$。
- 当前位置被翻的次数 $cl$。

对于每块，维护：

- 整块加的 tag $tt$。
- 整块翻转的 tag $tl$（也是翻转次数）。
- 当前块正面的数量 $nm$。
- 当前块的最大值 $mx$。

当散块操作或查询之前先重构（计算单点的 $cl,ct$ 和整块的 $nm$），操作或查询之后重算 $mx$。

重构时：

- 对新的 $cl$ 是偶数（当前是上面）的位置，$ct$ 这么更新：
  - 如果 $tl=0$ 要加上 $tt$。
  - 如果 $tl\ne0$ 要赋值成 $tt$。
- 对新的 $cl$ 是奇数的位置要赋值成 $0$。

```cpp
void rbld(int x) {
	if(!tl[x]) {
		nm[x]=0;
		for(int i=L[x];i<=R[x];i++) {
			if(!(cl[i]&1)) ct[i]+=tt[x],nm[x]++;
			else ct[i]=0;
		}
		tt[x]=0;
		return;
	}
	nm[x]=0;
	for(int i=L[x];i<=R[x];i++) {
		cl[i]+=tl[x];
		if(!(cl[i]&1)) ct[i]=tt[x],nm[x]++;
		else ct[i]=0;
	}
	tt[x]=tl[x]=0;
}
```

整块操作直接打 tag 即可。

细节比较多，具体看[代码](https://atcoder.jp/contests/abc441/submissions/72563940)。

---

### 题解 3：题解：AT_abc441_g [ABC441G] Takoyaki and Flip

- 作者：SClan_Official（UID 911054）
- 发布时间：2026-01-19 13:12
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/bcm1hfdm

数据范围 $2\times 10^5$，考虑分块。

显然对于每个块你需要处理一个最大值 `maxp`，还有一个加法标记 `added` 和翻转标记 `flipped`。但是这样还不够，一是整体加的时候如果存在朝上的则 `maxp` 也会增加，但如果全都是朝下的那就没用。所以还需要一个 `iszero`（因为在 C++ 中会重名，所以以下称作 `iszzero`）标记，表示是否全部朝下。同时由于你要翻转还需要一个 `iszone` 标记，表示是否全部朝上。然后为了处理清零操作，还需要一个 `setzero` 标记。

而对于每个元素，需要处理一个 `cnt` 表示它的数字（加上这一块的 `added` 得到真实数值），还有 `ontop` 表示是否向上（异或这一块的 `flipped` 得到真实数值）。

你会发现有个问题就是如果清零之后再整体加，那么因为 `setzero` 标记还在所以会被认为没有加。而如果把 `setzero` 设成 `false`，那么假设原本就有一些元素非 $0$，这些元素原本被置 $0$ 的但是会被认为是没有置 $0$。解决方法也很简单，你让 `added` 标记优先级在 `setzero` 之上，整体加就不动 `setzero` 标记，而清空就把 `setzero` 设成 `true` 的同时把 `added` 设成 `false`。

而对于块内，我们考虑直接暴力，因为最多只有左边和右边两个不完整的块。暴力修改一部分也不好做，所以考虑实现一个函数 `notag` 把某一个块打回原形，也即处理 `flipped`，`added`，`setzero` 的 tag，同时计算 `maxp`，`iszzero`，`iszone`，`ontop` 和 `cnt`。显然可以做到块长 $\mathcal O(B)$ 的时间复杂度。

那么对于操作一，我们先处理块内，然后对于整块增其 `added` 标记，如果 `iszzero` 不为 `false` 则同时增加其 `maxp` 标记。

对于操作二，先处理块内，对于整块首先将 `added` 标记和 `maxp` 置零，然后交换 `iszzero` 和 `iszone`，同时翻转 `flipped` 标记，然后设置 `setzero` 标记。

对于询问你直接求个 $\max$ 就行了。

三种操作时间复杂度都是 $\mathcal O\left(B+\dfrac{N}{B}\right)$，取 $B=\mathcal O(\sqrt{N})$ 得到最优时间复杂度 $\mathcal O\left(Q\sqrt{N}\right)$，再加上一个预处理的时间复杂度 $\mathcal O(N)$ 得到 $O\left(N+Q\sqrt{N}\right)$。

注意预处理要把 `ontop` 和 `iszone` 置 $1$，同时注意 `ontop` 处理最后一个块时的越界问题（可以通过把数组开大避免）。

:::info[代码&提交记录]

[submission](https://atcoder.jp/contests/abc441/submissions/72574068)。

```cpp
#include <cstdio>
#include <cmath>
#include <iostream>
#include <algorithm>

using namespace std;

bool ontop[300005], flipped[455], setzero[455], iszzero[455], iszone[455];
long long cnt[300005], added[455], maxp[455];

int main()
{
	int n, q;
	scanf("%d%d", &n, &q);
	int blksz = sqrt(n);
	for (int i = 1; i <= n; i++)
	{
		ontop[i] = true;
	}
	for (int i = 1; i <= (n + blksz - 1) / blksz; i++)
	{
		iszone[i] = true;
	}
	auto notag = [&](int id) -> void
		{
			if (flipped[id])
			{
				for (int i = (id - 1) * blksz + 1; i <= id * blksz; i++)
				{
					ontop[i] ^= 1;
				}
				flipped[id] = false;
			}
			if (setzero[id])
			{
				iszzero[id] = true;
				iszone[id] = true;
				maxp[id] = 0;
				for (int i = (id - 1) * blksz + 1; i <= id * blksz; i++)
				{
					if (ontop[i]) cnt[i] = added[id];
					else cnt[i] = 0;
					if (cnt[i] > maxp[id]) maxp[id] = cnt[i];
					if (ontop[i]) iszzero[id] = false;
					else iszone[id] = false;
				}
				added[id] = 0;
				setzero[id] = false;
				return;
			}
			maxp[id] = 0;
			iszzero[id] = true;
			iszone[id] = true;
			for (int i = (id - 1) * blksz + 1; i <= id * blksz; i++)
			{
				cnt[i] += added[id];
				if (!ontop[i]) cnt[i] = 0;
				if (cnt[i] > maxp[id]) maxp[id] = cnt[i];
				if (ontop[i]) iszzero[id] = false;
				else iszone[id] = false;
			}
			added[id] = 0;
		};
	auto getontop = [&](int i) { return ontop[i] ^ flipped[(i + blksz - 1) / blksz]; };
	while (q--)
	{
		int op, l, r;
		scanf("%d%d%d", &op, &l, &r);
		int lid = (l + blksz - 1) / blksz, rid = (r + blksz - 1) / blksz;
		if (op == 1)
		{
			int x;
			scanf("%d", &x);
			notag(lid);
			notag(rid);
			if (lid == rid)
			{
				for (int i = l; i <= r; i++)
				{
					if (getontop(i)) cnt[i] += x;
					if (cnt[i] > maxp[lid]) maxp[lid] = cnt[i];
				}
				notag(lid);
			}
			else
			{
				for (int i = l; i <= lid * blksz; i++)
				{
					if (getontop(i)) cnt[i] += x;
					if (cnt[i] > maxp[lid]) maxp[lid] = cnt[i];
				}
				notag(lid);
				for (int i = (rid - 1) * blksz + 1; i <= r; i++)
				{
					if (getontop(i)) cnt[i] += x;
					if (cnt[i] > maxp[rid]) maxp[rid] = cnt[i];
				}
				notag(rid);
				for (int i = lid + 1; i < rid; i++)
				{
					added[i] += x;
					if (!iszzero[i]) maxp[i] += x;
				}
			}
		}
		else if (op == 2)
		{
			notag(lid);
			notag(rid);
			if (lid == rid)
			{
				for (int i = l; i <= r; i++)
				{
					ontop[i] ^= 1;
				}
				notag(lid);
			}
			else
			{
				for (int i = l; i <= lid * blksz; i++)
				{
					ontop[i] ^= 1;
				}
				notag(lid);
				for (int i = (rid - 1) * blksz + 1; i <= r; i++)
				{
					ontop[i] ^= 1;
				}
				notag(rid);
				for (int i = lid + 1; i < rid; i++)
				{
					setzero[i] = true;
					flipped[i] ^= 1;
					maxp[i] = 0;
					added[i] = 0;
					if (iszzero[i])
					{
						iszone[i] = true;
						iszzero[i] = false;
					}
					else if (iszone[i])
					{
						iszone[i] = false;
						iszzero[i] = true;
					}
				}
			}
		}
		else
		{
			long long maxn = 0;
			notag(lid); notag(rid);
			if (lid == rid)
			{
				for (int i = l; i <= r; i++)
				{
					if (ontop[i] && cnt[i] > maxn) maxn = cnt[i];
				}
				printf("%lld\n", maxn);
			}
			else
			{
				for (int i = l; i <= lid * blksz; i++)
				{
					if (ontop[i] && cnt[i] > maxn) maxn = cnt[i];
				}
				for (int i = (rid - 1) * blksz + 1; i <= r; i++)
				{
					if (ontop[i] && cnt[i] > maxn) maxn = cnt[i];
				}
				for (int i = lid + 1; i < rid; i++)
				{
					if (maxp[i] > maxn) maxn = maxp[i];
				}
				printf("%lld\n", maxn);
			}
		}
	}
	return 0;
}
// 让我们把世界分块吧！
```
:::

---

### 题解 4：题解：AT_abc441_g [ABC441G] Takoyaki and Flip

- 作者：RainRecall（UID 761125）
- 发布时间：2026-01-19 22:11
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/sygychcm

ABCDEG，请输入文本。

直接对于题目给出的操作维护两种懒标记 $z_1$ 和 $z_2$，$z_1$ 表示区间加标记，$z_2$ 表示翻转标记次数。

类似线段树 $2$，两个标记的顺序需要考虑，我们发现翻转的同时会清空，那区间加标记就没了，所以先下传 $z_2$ 再下传 $z_1$ 是对的。

每个节点可以再维护区间有多少盘子是正的，下传 $z_2$ 的时候可以通过 $z_2$ 的奇偶性得到这个值的变化。那么下传 $z_1$ 的时候只需要判断子节点的该值是否为 $0$ 就可以知道是否应该更新它。修改的时候本质和 pushdown 相同。

于是解决，时间复杂度 $O(n\log n)$。

```cpp
#include<bits/stdc++.h>
#define int long long
#define N 200005
using namespace std;
int n,q,mx[N*4],f[N*4],z[N*4],z2[N*4],inf=1e18;
void pushup(int x){
	mx[x]=max(mx[x*2],mx[x*2+1]);
	f[x]=f[x*2]+f[x*2+1];
}
void pushdown(int x,int l,int r,int mid){
	if(z2[x]){
		if(z2[x]%2)f[x*2]=mid-l+1-f[x*2],f[x*2+1]=r-mid-f[x*2+1];
		z2[x*2]+=z2[x];z2[x*2+1]+=z2[x];z[x*2]=0;z[x*2+1]=0;
		mx[x*2]=mx[x*2+1]=0;z2[x]=0;
	}
	if(z[x]){
		if(f[x*2])z[x*2]+=z[x],mx[x*2]+=z[x];
		if(f[x*2+1])z[x*2+1]+=z[x],mx[x*2+1]+=z[x];
		z[x]=0;
	}
}
void build(int x,int l,int r){
	if(l==r){
		f[x]=1;return;
	}
	int mid=(l+r)>>1;
	build(x*2,l,mid);build(x*2+1,mid+1,r);
	pushup(x);
}
void update1(int x,int l,int r,int ql,int qr,int k){
	if(ql<=l&&r<=qr){
		if(f[x])mx[x]+=k,z[x]+=k;return;
	}
	int mid=(l+r)>>1;pushdown(x,l,r,mid);
	if(ql<=mid)update1(x*2,l,mid,ql,qr,k);
	if(qr>mid)update1(x*2+1,mid+1,r,ql,qr,k);
	pushup(x);
}
void update2(int x,int l,int r,int ql,int qr){
	if(ql<=l&&r<=qr){
		mx[x]=0;++z2[x];f[x]=r-l+1-f[x];z[x]=0; 
		return;
	}
	int mid=(l+r)>>1;pushdown(x,l,r,mid);
	if(ql<=mid)update2(x*2,l,mid,ql,qr);
	if(qr>mid)update2(x*2+1,mid+1,r,ql,qr);
	pushup(x);
}
int query(int x,int l,int r,int ql,int qr){
	if(ql<=l&&r<=qr)return mx[x];
	int mid=(l+r)>>1,ans=0;pushdown(x,l,r,mid); 
	if(ql<=mid)ans=max(ans,query(x*2,l,mid,ql,qr));
	if(qr>mid)ans=max(ans,query(x*2+1,mid+1,r,ql,qr));
	return ans;
}
signed main(){
	ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
	cin>>n>>q;
	build(1,1,n); 
	for(int i=1;i<=q;++i){
		int op,l,r,x;cin>>op>>l>>r;
		if(op==1)cin>>x,update1(1,1,n,l,r,x);
		else if(op==2)update2(1,1,n,l,r);
		else cout<<query(1,1,n,l,r)<<'\n';
	}
	return 0;
}

```

---

### 题解 5：题解：AT_abc441_g [ABC441G] Takoyaki and Flip

- 作者：EverLasting725（UID 1127328）
- 发布时间：2026-01-19 15:06
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/7xlnoq3b

## 题意

给你一些初始时正面朝上的盘子，对它进行 $q$ 次以下操作：

1. 将区间 $(l, r)$ 内所有正面朝上的盘子上放 $x$ 个物品。

2. 将区间 $(l, r)$ 内所有盘子翻转，并清空上面的物品。

3. 求区间 $(l, r)$ 内所有盘子中最多的物品数量。

## 思路

显然，在最后一次翻转操作之前的所有区间加操作无用的，这里有点类似线段树的区间覆盖问题，考虑如何用线段树维护以及如何打标记。

考虑标记的合并，设进行了 $a$ 次操作一， $b$ 次操作二的标记为 $(a,b)$，若另一个标记 $(c,d)$ 与之合并。当 $c=0$ 时，说明没有二操作去覆盖前面的一操作，则标记变为 $(a,b + d)$。否则后面的二操作将其覆盖，标记变为 $(a+c,d)$。

考虑到只维护最大值是不可行的，因为对全反的盘子中放东西是不能对最大值造成影响的，所以考虑对记录正反盘子的个数，显然是好维护的。加标记时分讨一下即可，可以参考一下代码，这里不再赘述。

## 代码（轻微压行）

```cpp
struct tag{
    int a, b;
    tag(int owo = 0, int qwq = 0){a = owo, b = qwq;}
}t[N << 2];
tag operator + (const tag&a, const tag&b){return ((b.a == 0) ? tag(a.a, a.b + b.b) : tag(a.a + b.a, b.b));}
struct tr{ int x, y, z;} s[N << 2];
#define ls id << 1
#define rs id << 1 | 1 
#define mid ((l + r) >> 1)
inline void add(tr &p, tag q){
    if(q.a % 2 == 0 && p.y == 0) p = {0, p.y, p.z};
    else if(q.a == 0 && p.y != 0) p = {p.x + q.b, p.y, p.z};
    else if(q.a > 0 && q.a % 2 == 0 && p.y != 0) p = {q.b, p.y, p.z};
    else if(q.a % 2 == 1 && p.z == 0) p = {0, p.z, p.y};
    else if(q.a % 2 == 1 && p.z != 0) p = {q.b, p.z, p.y};
}
inline void pushdown(int id){
    if(t[id].a || t[id].b){
        t[ls] = t[ls] + t[id], add(s[ls], t[id]);
        t[rs] = t[rs] + t[id], add(s[rs], t[id]);
        t[id] = {0, 0};
    }
}
inline void pushup(int id){s[id] = {max(s[ls].x, s[rs].x), s[ls].y + s[rs].y, s[ls].z + s[rs].z};}
inline void build(int id = 1, int l = 1, int r = n){
    if(l == r) return s[id] = {0, 1, 0}, void();
    build(ls, l, mid), build(rs, mid + 1, r);
    pushup(id);
}
inline void upd(int L, int R, tag v, int id = 1, int l = 1, int r = n){
    if(L <= l && r <= R){ t[id] = t[id] + v, add(s[id], v); return;}
    pushdown(id); 
    if(L <= mid) upd(L, R, v, ls, l, mid);
    if(R > mid) upd(L, R, v, rs, mid + 1, r);
    pushup(id);
}
inline int query(int L, int R, int id = 1, int l = 1, int r = n){
    if(L <= l && r <= R) return s[id].x;
    pushdown(id); int res = 0;
    if(L <= mid) res = max(res, query(L, R, ls, l, mid));
    if(R > mid) res = max(res, query(L, R, rs, mid + 1, r));
    return res;
}
signed main(){
    cin >> n >> q; build();
    for(int i = 1, op, l, r, x; i <= q; ++i){
        cin >> op;
        if(op == 1) cin >> l >> r >> x, upd(l, r, tag(0, x));
        else if(op == 2) cin >> l >> r, upd(l, r, tag(1, 0));
        else cin >> l >> r, cout << query(l, r) << '\n';
    }
    return 0;
}

```

---

### 题解 6：题解：AT_abc441_g [ABC441G] Takoyaki and Flip

- 作者：xiaoshumiao（UID 1008513）
- 发布时间：2026-01-18 17:51
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/6uszguka

看到题目很容易想到线段树，关键在于怎么维护以及维护哪些东西。

首先肯定要维护区间盘子内章鱼烧数量的最大值。但是，$1$ 操作不能直接给每个区间的最大值都加上 $X$，需要判断区间内的盘子是否全部朝下，如果是，那么最大值仍保持为 $0$。

因此，我们维护一个变量 $type$，值为 $1$ 代表区间内盘子全部朝上，$2$ 代表有上有下，$3$ 代表全部朝下。$1$ 操作区间更新时检查 $type$ 即可。

接下来考虑 $2$ 操作。$2$ 操作相当于做了两件事：

1. 将区间最大值设为 $0$。
2. 将区间所有盘子反转。

对于第二件事，我们要再开一个懒标记 $flip$ 记录区间的盘子状态是否被翻转。下放时，如果需要反转，直接使 $type \gets 4-type$ 即可。

注意，第一件事和第二件事不能共用一个懒标记，因为一个代表是否操作过，一个代表操作次数的奇偶性。所以，我们要再开一个懒标记 $has$ 来处理第一件事。

具体细节可见代码：
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=2e5+10;
struct Node {
    int l,r,type; long long mx,lzy; bool has,flip;
    void tag1(long long x) { if(type!=3) mx+=x,lzy+=x; }
    void tag2() { has=true,mx=0,lzy=0; }
    void tag3() { flip^=1,type=4-type; }
}t[N<<2];
void pushup(int u) {
    t[u].mx=max(t[u<<1].mx,t[u<<1|1].mx);
    if(t[u<<1].type==1&&t[u<<1|1].type==1) t[u].type=1;
    else if(t[u<<1].type==3&&t[u<<1|1].type==3) t[u].type=3;
    else t[u].type=2;
}
void build(int u,int l,int r) {
    t[u].l=l,t[u].r=r;
    if(l==r) {
        t[u].type=1;
        return;
    }
    int m=(l+r)>>1;
    build(u<<1,l,m),build(u<<1|1,m+1,r);
    pushup(u);
}
void pushdown(int u) {
    if(t[u].has) t[u<<1].tag2(),t[u<<1|1].tag2(),t[u].has=false;
    if(t[u].flip) t[u<<1].tag3(),t[u<<1|1].tag3(),t[u].flip=false;
    if(t[u].lzy) t[u<<1].tag1(t[u].lzy),t[u<<1|1].tag1(t[u].lzy),t[u].lzy=0;
}
void update1(int u,int l,int r,int x) {
    if(l<=t[u].l&&t[u].r<=r) {
        t[u].tag1(x);
        return;
    }
    pushdown(u);
    if(l<=t[u<<1].r) update1(u<<1,l,r,x);
    if(r>=t[u<<1|1].l) update1(u<<1|1,l,r,x);
    pushup(u);
}
void update2(int u,int l,int r) {
    if(l<=t[u].l&&t[u].r<=r) {
        t[u].tag2(),t[u].tag3();
        return;
    }
    pushdown(u);
    if(l<=t[u<<1].r) update2(u<<1,l,r);
    if(r>=t[u<<1|1].l) update2(u<<1|1,l,r);
    pushup(u);
}
long long query(int u,int l,int r) {
    if(l<=t[u].l&&t[u].r<=r) return t[u].mx;
    pushdown(u);
    if(r<=t[u<<1].r) return query(u<<1,l,r);
    if(l>=t[u<<1|1].l) return query(u<<1|1,l,r);
    return max(query(u<<1,l,r),query(u<<1|1,l,r));
}
int main() {
    ios::sync_with_stdio(false),cin.tie(nullptr);
    int n,q; cin>>n>>q,build(1,1,n);
    while(q--) {
        int opt,l,r; cin>>opt>>l>>r;
        if(opt==1) {
            int x; cin>>x;
            update1(1,l,r,x);
        }
        if(opt==2) update2(1,l,r);
        if(opt==3) cout<<query(1,l,r)<<'\n';
    }
    return 0;
}
```

---

### 题解 7：abc441g

- 作者：__Inv_day_in_R__（UID 774202）
- 发布时间：2026-01-19 22:45
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/dioba9qa

# Part-1 懒标记设计
先看修改操作，我们发现经过操作 $2$ 后，之前无论用操作 $1$ 添加了多少章鱼烧，都会被吃掉，这时我们可以想到一个清晰的懒标记设计。

令操作 $a=(a_0,a_1)$ 表示对当前区间**先**进行了翻转盘子 $a_0$ 次，然后区间添加 $a_1$ 个章鱼烧。

考虑如何合并操作 $a$ 和 $b$：（以下写作 $a+b$，表示先进行 $a$ 操作然后进行 $b$ 操作。）

1. 若 $b_0>0$，也就是在 $a$ 操作后翻转了 $b_0$ 次，接下来区间加 $b_1$，使用之前发现的性质，我们发现 $a$ 操作中 $a_1$ 部分已经被完全清除，$a+b=(a_0+b_0,b_1)$。
2. 若 $b_0=0$，此时显然 $a+b=(a_0+b_0,a_1+b_1)$。

示例代码：（获得 `pushdown` 碎片）
```
array<int,2>operator+(array<int,2>a,array<int,2>b){
	if(b[0]==0)return{a[0],a[1]+b[1]};
	else return{a[0]+b[0],b[1]};
}
```

# Part-2 维护区间 $\max$
最简单的设计就是只维护区间 $\max$ 了。但是我们发现翻了的盘子不能放章鱼烧，如果经过一系列操作，区间内盘子已经全翻了，这时再来个区间加你不炸了？因此还需要维护区间内正反盘子个数。

# Part-3 懒标记下传
接下来考虑懒标记下传。

首先令区间状态为 $val=(val_0,val_1,val_2)$，分别表示最大值、正个数、反个数，需要下传的懒标记为 $tag=(tag_0,tag_1)$。

令 $val+tag=val'$。

我们发现翻转次数奇偶性可以影响 $val'_1$ 与 $val'_2$，因此分类讨论：
1. 若 $2\mid tag_0$：
   
   显然，此时 $val'_1=val_1$ 且 $val'_2=val_2$。

   尝试计算 $val'_0$，我们发现 $tag_0$ 是否为 $0$ 会影响结果，继续分类讨论：
   - 若 $tag_0=0$：
     
     此时只需区间加 $tag_1$ 即可。

     但是需要注意之前讲过的一点：
     > 我们发现翻了的盘子不能放章鱼烧。
     
     于是继续分类讨论区间内盘子是否全翻了：
     + 若 $val_1=0$，此时区间内正着的盘子数量为 $0$，显然无法放入章鱼烧，$val'=(0,val_1,val_2)$。
     + 若 $val_1\neq0$，此时最大值存在，直接加 $tag_1$ 即可，$val'=(val_0+tag_1,val_1,val_2)$。
   - 若 $tag_0\neq0$：

     与刚刚的情况类似，只是翻转多次后最大值会清零。
     + 若 $val_1=0$，此时区间内正着的盘子数量为 $0$，显然无法放入章鱼烧，$val'=(0,val_1,val_2)$。
     + 若 $val_1\neq0$，此时最大值清零，直接赋值为 $tag_1$ 即可，$val'=(tag_1,val_1,val_2)$。
2. 若 $2\nmid tag_0$：

   此时翻转次数为奇数，$val'_1=val_2$ 且 $val'_2=val_1$。

   由于是奇数，无需考虑 $0$ 的情况，直接分类讨论正着的盘子数量即可：（注意！由于先翻转再区间加，正着的盘子数量应该是 $val_2$ 而非之前的 $val_1$）
   - 若 $val_2=0$，此时区间内正着的盘子数量为 $0$，显然无法放入章鱼烧，$val'=(0,val_2,val_1)$。
   - 若 $val_2\neq0$，此时最大值清零，直接赋值为 $tag_1$ 即可，$val'=(tag_1,val_2,val_1)$。

示例代码：（获得 `pushdown` 碎片）
```
array<int,3>operator+(array<int,3>a,array<int,2>b){
	if(b[0]%2==0){
		if(b[0]==0){
			if(a[1]==0)return{0,a[1],a[2]};
			else return{a[0]+b[1],a[1],a[2]};
		}
		else{
			if(a[1]==0)return{0,a[1],a[2]};
			else return{b[1],a[1],a[2]};
		}
	}
	else{
		if(a[2]==0)return{0,a[2],a[1]};
		else return{b[1],a[2],a[1]};
	}
}
```
需要注意的是，线段树节点中对于正向盘子数量的初始化。

# Part-4 完整代码
```
struct node{
	int l,r;
	array<int,3>val;
	array<int,2>tag;
	node(array<int,3>v,array<int,2>t):val(v),tag(t){}
	node():val({0,0,0}),tag({0,0}){}
}tr[800010];
void build(int l,int r,int p){
	tr[p].l=l,tr[p].r=r;
	if(l==r){
		tr[p].val={0,1,0};
		tr[p].tag={0,0};
		return;
	}
	int mid=(l+r)>>1;
	build(l,mid,p<<1);
	build(mid+1,r,p<<1|1);
	tr[p].val=tr[p<<1].val+tr[p<<1|1].val;
}
void update(int l,int r,int p,array<int,2>x){
	if(tr[p].l>=l&&tr[p].r<=r){
		tr[p].tag=tr[p].tag+x;
		tr[p].val=tr[p].val+x;
		return;
	}
	int mid=(tr[p].l+tr[p].r)>>1;
	pushdown(p);
	if(l<=mid)update(l,r,p<<1,x);
	if(r>mid)update(l,r,p<<1|1,x);
	tr[p].val=tr[p<<1].val+tr[p<<1|1].val;
}
int query(int l,int r,int p){
	if(tr[p].l>=l&&tr[p].r<=r)return tr[p].val[0];
	int mid=(tr[p].l+tr[p].r)>>1,ans=0;
	pushdown(p);
	if(l<=mid)ans=max(ans,query(l,r,p<<1));
	if(r>mid)ans=max(ans,query(l,r,p<<1|1));
	return ans;
}
void solve(){
	int n,q;
	cin>>n>>q;
	build(1,n,1);
	while(q--){
	    int op,l,r,x;
		cin>>op>>l>>r;
		if(op==1){
			cin>>x;
			update(l,r,1,{0,x});
		}
		else if(op==2){
			update(l,r,1,{1,0});
		}
		else{
			cout<<query(l,r,1)<<endl;
		}
	}
}
```

为了防止有人抄题解，`pushdown` 函数被我拆了。

---

### 题解 8：AT_abc441_g

- 作者：jojo222（UID 1046434）
- 发布时间：2026-01-18 07:32
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/4r3b8jaw

### 题解
直接想到线段树。

区间加。存一下是否有正面朝上的盘子，如果有，则最大值加 $x$。

区间翻转。区间最大值和区间加标记改为 $0$，然后翻转，发现需要存盘子三种状态（正面、有正有反、反面），标记也分三种状态（无、清空、清空并翻转）。

要将两者组合起来，先执行区间翻转标记，再执行区间加标记（其实反过来也行，只是再执行区间加的时候需要先清空区间翻转标记）。

时间复杂度 $O(Q\log N)$。
### 代码
实际上细节还是很多的。
```cpp
int n, q, op, l, r, x, c[800005], lz2[800005];
ll t[800005], lz1[800005];
void pushdown(int p)
{
	if(lz2[p] & 1) c[ls] = 2 - c[ls], c[rs] = 2 - c[rs];
	if(lz2[p] & 2) t[ls] = t[rs] = lz1[ls] = lz1[rs] = 0;
	if(lz2[p]) lz2[ls] = (lz2[p] ^ lz2[ls]) | 2, lz2[rs] = (lz2[p] ^ lz2[rs]) | 2;
	if(c[ls]) t[ls] += lz1[p], lz1[ls] += lz1[p];
	if(c[rs]) t[rs] += lz1[p], lz1[rs] += lz1[p];
	lz1[p] = lz2[p] = 0;
}
void pushup(int p)
{
	t[p] = max(t[ls], t[rs]);
	if(!c[ls] && !c[rs]) c[p] = 0;
	else if(c[ls] == 2 && c[rs] == 2) c[p] = 2;
	else c[p] = 1;
}
void upd1(int p, int l, int r, int tl, int tr, int x)
{
	if(tl <= l && r <= tr)
	{
		if(c[p]) t[p] += x;
		lz1[p] += x;
		return;
	}
	pushdown(p);
	int m = (l + r) >> 1;
	if(tl <= m) upd1(ls, l, m, tl, tr, x);
	if(tr > m) upd1(rs, m+1, r, tl, tr, x);
	pushup(p);
}
void upd2(int p, int l, int r, int tl, int tr)
{
	if(tl <= l && r <= tr)
	{
		t[p] = lz1[p] = 0, c[p] = 2 - c[p], lz2[p] = (lz2[p] | 2) ^ 1;
		return;
	}
	pushdown(p);
	int m = (l + r) >> 1;
	if(tl <= m) upd2(ls, l, m, tl, tr);
	if(tr > m) upd2(rs, m+1, r, tl, tr);
	pushup(p);
}
ll qry(int p, int l, int r, int tl, int tr)
{
	if(tl <= l && r <= tr) return t[p];
	pushdown(p);
	int m = (l + r) >> 1;
	ll ans = 0;
	if(tl <= m) ans = qry(ls, l, m, tl, tr);
	if(tr > m) ans = max(ans, qry(rs, m+1, r, tl, tr));
	pushup(p);
	return ans;
}
int main()
{
	read(n, q);
	rep(i, 1, n << 2) c[i] = 2;
	while(q--)
	{
		read(op, l, r);
		if(op == 1) read(x), upd1(1, 1, n, l, r, x);
		else if(op == 2) upd2(1, 1, n, l, r);
		else write(qry(1, 1, n, l, r), '\n');
	}
	return 0;
}
```
注：
- $c$ 数组代表盘子的状态，反面 $0$，有正有反 $1$，正面 $2$。
- $lz2$ 数组代表区间翻转标记，其中 $2$ 代表是否清空，$1$ 代表是否翻转，只清空的意思是翻转偶数次抵消了。

---

### 题解 9：题解：AT_abc441_g [ABC441G] Takoyaki and Flip

- 作者：HawkWang（UID 854262）
- 发布时间：2026-01-19 17:00
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/lbb5gvfc

信息很好维护，这边推荐是写封装好的线段树，将节点信息和懒标记信息也封装成结构体，每次使用不用动线段树本身，修改这两个结构体即可。

思考节点要维护什么信息。首先要维护区间的最大值，然后要维护区间内正面朝上的盘子数量。

思考懒标记要维护什么信息以及如何合并。我们要实现区间加和区间翻功能，还要置零，后两个直接压在一起维护，注意进行两次操作二后并非等同于无事发生，而是置零操作。

根据以上思考，随便写写懒标记合并，节点信息合并以及懒标记与节点合并，这题就做完了。

附封装节点和懒标记结构体。

```cpp
struct tag{
  int ad, flip;//flip为0表示无操作2，为1表示有奇数次操作2，为2表示有偶数次操作2
  tag() : ad(0), flip(0) {}
  tag(int a, int b) : ad(a), flip(b) {}
  inline bool operator () ()const{
    return ad || flip;
  }
  inline tag operator * (const tag& o) const{
    int t;
    if (!flip && !o.flip) t = 0;
    else if (!flip) t = o.flip;
    else if (!o.flip) t = flip;
    else t = (flip == o.flip ? 2 : 1);
    return {(o.flip ? o.ad : ad + o.ad), t};
  }
};
struct node{
  int mx, c, len;
  node() : mx(0), c(1), len(1) {}
  node(int a, int b, int c) : mx(a), c(b), len(c) {}
  inline node operator + (const node& o) const{
    return {max(mx, o.mx), c + o.c, len + o.len};
  }
  inline node operator * (const tag& o) const{
    node ret = *this;
    if (o.flip){
      ret.mx = 0;
      if (o.flip == 1) ret.c = len - c;
    }
    if (ret.c)
      ret.mx += o.ad;
    return ret;
  }
};
```

---

### 题解 10：题解：AT_abc441_g [ABC441G] Takoyaki and Flip

- 作者：RpUtl（UID 731650）
- 发布时间：2026-01-19 16:45
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/3m0ag8gv

::::info[注意]

本文在格式上借鉴了[这篇题解](https://www.luogu.com.cn/article/ny3z5c1i)。

::::

如你所见，这是一道 diff 为 $1985$ 的题目，而此时比赛已经过了 $66$ 分钟了，想要在剩下的不到 $40$ 分钟里完整的做完一道 DS，看上去比较困难。

你十分的惊慌，前 $6$ 题通过时间都不算早，且两发罚时意味着你这道题无法做出来将面对 rating $-514$ 的到来。

你冷静地思考了一会，发现这是极其纯粹的懒标记线段树，难度并没有很大，你逐渐有了一些自信。

懒标记线段树的重要方法在于能否将区间操作转化为全局操作。考虑维护区间最大章鱼烧数，区间向上的盘子数（用来打第一种操作的懒标记），每个向上的盘子放了多少个章鱼烧，这个区间的盘子翻转了几次。

若对一个区间操作一，若有向上的盘子，则修改最大值和加法标记。

若对一个区间操作二（假设翻转了 $k$ 次），则无论如何最大值和懒标记都要归零，如果 $k$ 为奇数，则区间向上的盘子数变成原本向下的盘子数，最后打上翻转标记。

下传懒标记时，先下传翻转标记再下传加法标记，因为翻转会使得加法标记清空从而使得下传的信息缺失。

你快速的写好了代码，并在距离比赛还有 $15$ 分钟的时候提交了代码，第三个样例的 WA 告诉你还不够。

比赛只剩下了 $15$ 分钟，你真的能 AC 这道题目吗？

在耀眼的光芒中，你看到了 ABC438 因为 F 题失误导致时间完全无法冲击 G 的无奈。

在耀眼的光芒中，你看到了 ABC432 因为 AC 了 G 题导致过于兴奋，失去了冷静的思考，最终没有 AC 掉 F 题的后悔。

在耀眼的光芒中，你看到了 ABC408 因为没有注意到原题，最终没有 AK 这场 ABC 的懊恼。

怎么办，这次也要像以往一样，选择放弃吗？

没有时间留给你悲伤，你选择了相信自己的代码只是考虑不周，整体没有问题。

于是在最后的三分钟里，你发现了代码的最后一个问题：你误认为向上的盘子只有可能在区间打上翻转标记的时候会被更新，但如果在一个区间单侧子区间递归，翻转的信息就无法返回，所以需要再 pushup 函数中更新区间向上盘子数。

在耀眼的光芒中，你仿佛看到了未来，加上这样的一行代码，在十秒的等待后，获得了一个绿色的 AC。


```cpp
#include <iostream>
#include <cstdio>
using namespace std;
const int N=2e5+10;
typedef long long ll;
struct sgt{
	int num[N<<2],tag2[N<<2];
	ll mx[N<<2],tag1[N<<2];
	#define ls (p<<1)
	#define rs (p<<1|1)
	void pushup(int p){
		mx[p]=max(mx[ls],mx[rs]);
		num[p]=num[ls]+num[rs];
	}
	void build(int p,int l,int r){
		num[p]=r-l+1;
		if(l==r)return;
		int mid=(l+r)>>1;
		build(ls,l,mid);
		build(rs,mid+1,r);
	} 
	void maketag1(int p,ll x){
		if(num[p]){
			tag1[p]+=x;
			mx[p]+=x;
		}
		return;
	}
	void maketag2(int p,int l,int r,int k){
		mx[p]=0,tag1[p]=0;
		if(k&1)num[p]=r-l+1-num[p];
		tag2[p]+=k;
	}
	void pushdown(int p,int l,int r){
		int mid=(l+r)>>1;
		if(tag2[p]){
			maketag2(ls,l,mid,tag2[p]);
			maketag2(rs,mid+1,r,tag2[p]);
			tag2[p]=0;
		}
		if(tag1[p]){
			maketag1(ls,tag1[p]);
			maketag1(rs,tag1[p]);
			tag1[p]=0;
		}
	}
	void add(int p,int l,int r,int L,int R,int x){
		if(L<=l&&r<=R){
			maketag1(p,x);
		}else{
			int mid=(l+r)>>1;pushdown(p,l,r);
			if(L<=mid)add(ls,l,mid,L,R,x);
			if(R>mid)add(rs,mid+1,r,L,R,x);
			pushup(p);
		}
	} 
	void rev(int p,int l,int r,int L,int R){
		if(L<=l&&r<=R){
			maketag2(p,l,r,1);
		}else{
			int mid=(l+r)>>1;pushdown(p,l,r);
			if(L<=mid)rev(ls,l,mid,L,R);
			if(R>mid)rev(rs,mid+1,r,L,R);
			pushup(p);
		}
	}
	ll ask(int p,int l,int r,int L,int R){
		if(L<=l&&r<=R)return mx[p];
		ll cnt=0,mid=(l+r)>>1;pushdown(p,l,r);
		if(L<=mid)cnt=max(cnt,ask(ls,l,mid,L,R));
		if(R>mid)cnt=max(cnt,ask(rs,mid+1,r,L,R));
		return cnt;
	}
}tr;
int n,q;
int main(){
	scanf("%d %d",&n,&q);
	tr.build(1,1,n);
	while(q--){
		int o,l,r,x;
		scanf("%d %d %d",&o,&l,&r);
		if(o==1){
			scanf("%d",&x);
			tr.add(1,1,n,l,r,x);
		}else if(o==2){
			tr.rev(1,1,n,l,r);
		}else{
			printf("%lld\n",tr.ask(1,1,n,l,r));
		}
	}
	return 0;
}
```

你终于 AK 了 ABC。

![](https://cdn.luogu.com.cn/upload/image_hosting/5z0jv6nr.png)

驻波真的很烫，连这种简单的 ABC 都差点没 AK。

---

### 题解 11：题解：AT_abc441_g [ABC441G] Takoyaki and Flip

- 作者：I_Love_DS（UID 1118614）
- 发布时间：2026-01-19 12:05
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/b6w7dw1p

## 思路

线段树。

先看操作二，分析性质：我们进行一次，区间内就没有魔丸了。反转标记好整，翻转一次标记加一，朝上盘子个数更新。

再看操作一，就是把所有朝上的盘子里放魔丸。

操作三看出是区间最大值，考虑如何将两个区间合并，也就是 `pushup`；如何将标记下传，也就是 `pushdown`。

### 区间需要维护的信息

为了方便，维护一个区间左右端点。

维护答案区间最大值。

操作一需要看区间内是否有朝上盘子，所以我们维护一个朝上盘子个数。

区查区改，两种修改都需要标记。

```cpp
struct node {
	int l, r;
	int up, rvtg; // rvtg: 反转标记
	ll mx, stg; // stg: 区间加标记
} t[4 * N];
```

### pushup

较为简单，标记不用上传，只需要上传 `up` 和 `mx` 即可。

```cpp
void pushup(int k) {
	t[k].up = t[k + k].up + t[k + k + 1].up;
	t[k].mx = max(t[k + k].mx, t[k + k + 1].mx);
}
```

### maketag

如何打标记。

操作一是平凡的：如果区间内有盘子朝上，那么最大值直接改，随之标记增加。

操作二：由于更改一次整个区间里就没有魔丸了，区间加标记肯定也没了。修改反转标记和朝上盘子数。

**注意：反转标记不能维护成 bool 值，在这道题中，翻转两次和不翻转有本质差别。翻转两次相当于把上面的魔丸全部吃掉，盘子不动。**

```cpp
void maketag(int k, int op, ll z) {
	if (op == 1) {
		if (t[k].up) t[k].mx += z, t[k].stg += z;
	} else {
		if (z & 1) t[k].up = t[k].r - t[k].l + 1 - t[k].up; // 盘子有没有变化
		t[k].rvtg += z;
		t[k].mx = 0; // 
		t[k].stg = 0; // 我天生没有魔丸
	}
}
```

### pushdown

既然翻转标记会打掉加法标记，那么一定是先翻转再加法。

```cpp
void pushdown(int k) {
	if (t[k].rvtg) {
		maketag(k + k, 2, t[k].rvtg);
		maketag(k + k + 1, 2, t[k].rvtg);
		t[k].rvtg = 0;
	}
	if (t[k].stg) {
		maketag(k + k, 1, t[k].stg);
		maketag(k + k + 1, 1, t[k].stg);
		t[k].stg = 0;
	}
}
```

## 代码

写完这些其他都是板子了，全部代码贴下面了。

```cpp
#include <bits/stdc++.h>
#define ll long long
#define pii pair <int, int>
#define pll pair <ll, ll>
#define fi first
#define se second
#define y1 noip200
#define stp(x) fixed << setprecision(x)

using namespace std;

const int N = 5e5 + 50, p = 1e9 + 7, inf = 1 << 29;

int n, q;

struct node {
	int l, r;
	int up, rvtg;
	ll mx, stg;
} t[4 * N];

void maketag(int k, int op, ll z) {
	if (op == 1) {
		if (t[k].up) t[k].mx += z, t[k].stg += z;
	} else {
		if (z & 1) t[k].up = t[k].r - t[k].l + 1 - t[k].up;
		t[k].rvtg += z;
		t[k].mx = 0;
		t[k].stg = 0;
	}
}

void pushdown(int k) {
	if (t[k].rvtg) {
		maketag(k + k, 2, t[k].rvtg);
		maketag(k + k + 1, 2, t[k].rvtg);
		t[k].rvtg = 0;
	}
	if (t[k].stg) {
		maketag(k + k, 1, t[k].stg);
		maketag(k + k + 1, 1, t[k].stg);
		t[k].stg = 0;
	}
}

void pushup(int k) {
	t[k].up = t[k + k].up + t[k + k + 1].up;
	t[k].mx = max(t[k + k].mx, t[k + k + 1].mx);
}

void build(int k, int l, int r) {
	t[k].l = l;
	t[k].r = r;
	if (l == r) {
		t[k].up = 1;
		t[k].mx = 0;
		return;
	}
	int mid = (l + r) / 2;
	build(k + k, l, mid);
	build(k + k + 1, mid + 1, r);
	pushup(k);
}

void modify(int k, int l, int r, int x, int y, int op, ll z) {
	if (l == x && r == y) {
		maketag(k, op, z);
		return;
	}
	pushdown(k);
	int mid = (l + r) / 2;
	if (y <= mid) modify(k + k, l, mid, x, y, op, z);
	else if (x > mid) modify(k + k + 1, mid + 1, r, x, y, op, z);
	else modify(k + k, l, mid, x, mid, op, z), modify(k + k + 1, mid + 1, r, mid + 1, y, op, z);
	pushup(k);
}

ll query(int k, int l, int r, int x, int y) {
	if (l == x && r == y) return t[k].mx;
	pushdown(k);
	int mid = (l + r) / 2;
	ll res = 0;
	if (y <= mid) res = query(k + k, l, mid, x, y);
	else if (x > mid) res = query(k + k + 1, mid + 1, r, x, y);
	else res = max(query(k + k, l, mid, x, mid), query(k + k + 1, mid + 1, r, mid + 1, y));
	pushup(k);
	return res;
}

void init() {

}

void solve() {
	cin >> n >> q;
	build(1, 1, n);
	while (q--) {
		int op, l, r;
		ll x;
		cin >> op >> l >> r;
		if (op == 1) {
			cin >> x;
			modify(1, 1, n, l, r, 1, x);
		} else if (op == 2) {
			modify(1, 1, n, l, r, 2, 1);
		} else cout << query(1, 1, n, l, r) << endl;
	}
}

int main() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	init();
	int t = 1;
	// cin >> t;
	while (t--) solve();
	return 0;
}

```

---

### 题解 12：题解：AT_abc441_g [ABC441G] Takoyaki and Flip

- 作者：Unac_Zhou（UID 642011）
- 发布时间：2026-01-19 10:34
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/b4bjatt8

纯水题，代码很短。一眼线段树。首先维护最大值。

考虑章鱼烧放不了当且仅当盘子全朝下，因此维护当前盘子有三种情况：全朝下，全朝上（可能整体反转）或朝上朝下都有。

:::info[tag 维护]
至于 tag，记录清空和相加，显然先清空在相加。清空情况有三种情况：不清空，清空并反转（清空奇数次），清空不反转（偶数次）。

tag 叠加，考虑线段树通性：一定先操作孩子 tag，再操作父亲 tag。分类一下就行。
:::
:::success[code]
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll N=2e5+10,K=N<<2;
ll p[K],s[K],P[K],S[K],x,y,k,n,q;
void mt(ll u,ll v){
	if(S[u]) p[v]=P[v]=0;
	if(S[u]==1) s[v]=2-s[v],
	S[v]=S[v]==1?2:1;
	else if(S[u]&&!S[v]) S[v]=2;
	if(s[v]<2) p[v]+=P[u],P[v]+=P[u];
}
ll cal(ll u,ll l,ll r){
	if(x<=l&&r<=y){
		if(k<0) S[u]=S[u]==1?2:1,
		p[u]=P[u]=0,s[u]=2-s[u];
		else if(s[u]<2)
		p[u]+=k,P[u]+=k;
		return p[u];
	}
	ll m=l+r>>1,L=u<<1,R=L|1,as=0;
	mt(u,L),mt(u,R),P[u]=S[u]=0;
	if(x<=m) as=max(as,cal(L,l,m));
	if(m<y) as=max(as,cal(R,m+1,r));
	s[u]=s[L]==s[R]?s[L]:1;
	p[u]=max(p[L],p[R]); return as;
}
int main(){
	scanf("%lld%lld",&n,&q);
	while(q--){
		scanf("%lld",&k),k-=3;
		scanf("%lld%lld",&x,&y);
		if(k<-1) scanf("%lld",&k);
		ll s=cal(1,1,n);
		if(!k) printf("%lld\n",s);
	}
	return 0;
}
```
:::

---

### 题解 13：题解：AT_abc441_g [ABC441G] Takoyaki and Flip

- 作者：ZHR100102（UID 947153）
- 发布时间：2026-01-19 07:43
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/1lyllku0

[Blog](https://www.cnblogs.com/zhr0102/p/19190880)

简单题，如果有 Info & Tag 线段树模板的话应该 5min 就能秒掉。

首先尝试设计半群以维护这题的信息。

对于 Info 部分：
- 查询的是最大值，所以要维护变量 $mx$。
- 进行区间加的时候要看区间内的 $0/1$ 个数（$0$ 表示向下，$1$ 表示向上），所以要维护两个变量 $cnt_0, cnt_1$ 表示 $0/1$ 的个数。

对于 Tag 部分：
- 区间加显然要维护变量 $ad$，表示在完成区间清空 + 翻转的操作后，$1$ 的位置要加多少。
- 区间清空显然要维护变量 $clr\in\{0, 1\}$，表示是否要清空 Info 的 $mx$ 和原 Tag 的 $ad$。
- 区间翻转要维护变量 $flp\in\{0, 1\}$，表示是否要交换 Info 里的 $cnt_0, cnt_1$。

最后在结构体里，根据题意分别模拟 Info + Info、Tag + Tag、Info * Tag 的复合即可。

时间复杂度 $O(n+q\log n)$。

```cpp
#include <bits/stdc++.h>
#define fi first
#define se second
#define eb(x) emplace_back(x)
#define pb(x) push_back(x)
#define lc (p << 1)
#define rc ((p << 1) | 1)
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
typedef long double ldb;
typedef __int128 i128;
using pi = pair<int, int>;
const int N = 200005;
struct Tag{
    ll ad, flp, clr;
    Tag operator * (const Tag & t) const{
        Tag res = {
            ad,
            flp,
            clr
        };
        if(t.clr) res.clr = 1, res.ad = 0;
        if(t.flp) res.flp ^= 1;
        res.ad += t.ad;
        return res;
    }
};
struct Info{
    ll mx = 0, cnt0 = 0, cnt1 = 0;
    Info operator + (const Info & t) const{
        Info res = {
            max(mx, t.mx),
            cnt0 + t.cnt0,
            cnt1 + t.cnt1
        };
        return res;
    }
    Info operator * (const Tag & t) const{
        Info res = {
            mx,
            cnt0,
            cnt1
        };
        if(t.clr) res.mx = 0;
        if(t.flp) swap(res.cnt0, res.cnt1);
        if(res.cnt1) res.mx += t.ad;
        return res;
    }
};
struct Node{
    int l, r;
    bool havetag;
    Info info;
    Tag tag;
};
struct Segtree{
    Node tr[4 * N];
    void pushup(Node &p, Node ls, Node rs)
    {
        p.info = ls.info + rs.info;
    }
    void modify(Node &p, Tag tag)
    {
        p.info = p.info * tag;
        if(!p.havetag)
        {
            p.havetag = 1;
            p.tag = tag;
        }
        else p.tag = p.tag * tag;
    }
    void pushdown(int p)
    {
        if(tr[p].havetag)
        {
            modify(tr[lc], tr[p].tag);
            modify(tr[rc], tr[p].tag);
        }
        tr[p].havetag = 0;
    }
    void build(int p, int ln, int rn)
    {
        tr[p] = {ln, rn, 0, {0, 0, 1}, {0, 0, 0}};
        if(ln == rn) return;
        int mid = (ln + rn) >> 1;
        build(lc, ln, mid);
        build(rc, mid + 1, rn);
        pushup(tr[p], tr[lc], tr[rc]);
    }
    void update(int p, int ln, int rn, Tag tag)
    {
        if(ln <= tr[p].l && tr[p].r <= rn)
        {
            modify(tr[p], tag);
            return;
        }
        pushdown(p);
        int mid = (tr[p].l + tr[p].r) >> 1;
        if(ln <= mid) update(lc, ln, rn, tag);
        if(rn >= mid + 1) update(rc, ln, rn, tag);
        pushup(tr[p], tr[lc], tr[rc]); 
    }
    Node query(int p, int ln, int rn)
    {
        if(ln <= tr[p].l && tr[p].r <= rn) return tr[p];
        pushdown(p);
        int mid = (tr[p].l + tr[p].r) >> 1;
        if(rn <= mid) return query(lc, ln, rn);
        if(ln >= mid + 1) return query(rc, ln, rn);
        Node tmp;
        pushup(tmp, query(lc, ln, rn), query(rc, ln, rn));
        return tmp;
    }
} tr1;
int n, q;
int main()
{
    //freopen("sample.in", "r", stdin);
    //freopen("sample.out", "w", stdout);
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin >> n >> q;
    tr1.build(1, 1, n);
    while(q--)
    {
        int op, l, r, x;
        cin >> op >> l >> r;
        if(op == 1)
        {
            cin >> x;
            tr1.update(1, l, r, {x, 0, 0});
        }
        else if(op == 2)
        {
            tr1.update(1, l, r, {0, 1, 1});
        }
        else
        {
            Node res = tr1.query(1, l, r);
            cout << res.info.mx << "\n";
        }
    }    
    return 0;
}
```

---

### 题解 14：题解：AT_abc441_g [ABC441G] Takoyaki and Flip

- 作者：W_C_B_H（UID 527300）
- 发布时间：2026-01-19 19:42
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4vushf3m

根据题意不难想到线段树，关键在于维护哪些值、使用哪些懒标记。首先显然需要维护区间最大值，其次为了知道操作 $1$ 是否会让区间最大值 $+X$，还要分别维护当前区间内正、反面盘子的个数（或当前区间内是否存在正、反面盘子）。显然需要使用两个懒标记，分别记录区间加累计的值和区间翻转累计的次数。则对于三种操作：

- 操作 $1$：如果区间内有正面盘子，则区间最大值 $+X$，并将区间加的懒标记 $+X$；
- 操作 $2$：将区间最大值设为 $0$，交换区间内正、反面盘子的个数，并将区间翻转的懒标记 $+1$；
- 操作 $3$：与一般的区间 $\max$ 查询过程相同。

注意区间翻转的懒标记会影响区间加的懒标记，故对区间翻转的懒标记 `pushdown` 的时候要把子节点的区间加的懒标记清零，场上由于这个痛失 $575\text{pts}$。

[Submission](https://atcoder.jp/contests/abc441/submissions/72594638) & Code：

```cpp line-numbers
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=200005;
int n,q;
struct segtree
{
	struct node
	{
		int l,r,mx,up,dn,tag1,tag2;
		// mx: 区间 max, up: 区间正面盘子个数, dn: 区间反面盘子个数 
		// tag1: 放置(区间加)的懒标记, tag2: 吃(翻转)的懒标记 
		node(int _l=0,int _r=0)
		{
			l=_l, r=_r, mx=dn=tag1=tag2=0, up=_r-_l+1;
		}
	}t[N<<2];
	void pushup(int p)
	{
		t[p].mx=max(t[p<<1].mx,t[p<<1|1].mx);
		t[p].up=t[p<<1].up+t[p<<1|1].up;
		t[p].dn=t[p<<1].dn+t[p<<1|1].dn;
	}
	void pushdown(int p)
	{
		if(t[p].tag2)
		{
			for(int i=p<<1;i<=(p<<1|1);i++)
			{
				t[i].mx=0;
				if(t[p].tag2&1)
				{
					swap(t[i].up,t[i].dn);
				}
				t[i].tag1=0;	// 注意翻转后盘子清空, 要更新子节点的区间加懒标记 
				t[i].tag2+=t[p].tag2;
			}
			t[p].tag2=0;
		}
		if(t[p].tag1)
		{
			for(int i=p<<1;i<=(p<<1|1);i++)
			{
				if(t[i].up)
				{
					t[i].mx+=t[p].tag1;
				}
				t[i].tag1+=t[p].tag1;
			}
			t[p].tag1=0;
		}
	}
	void build(int p,int x,int y)
	{
		t[p]=node(x,y);
		if(x==y)
		{
			return;
		}
		int mid=(x+y)>>1;
		build(p<<1,x,mid);
		build(p<<1|1,mid+1,y);
		pushup(p);
	}
	void place(int p,int x,int y,int k)
	{
		int pl=t[p].l, pr=t[p].r;
		if(y<pl || pr<x)
		{
			return;
		}
		if(x<=pl && pr<=y)
		{
			if(t[p].up)
			{
				t[p].mx+=k;
				t[p].tag1+=k;
			}
			return;
		}
		pushdown(p);
		place(p<<1,x,y,k);
		place(p<<1|1,x,y,k);
		pushup(p);
	}
	void eat(int p,int x,int y)
	{
		int pl=t[p].l, pr=t[p].r;
		if(y<pl || pr<x)
		{
			return;
		}
		if(x<=pl && pr<=y)
		{
			t[p].mx=t[p].tag1=0;
			swap(t[p].up,t[p].dn);
			t[p].tag2++;
			return;
		}
		pushdown(p);
		eat(p<<1,x,y);
		eat(p<<1|1,x,y);
		pushup(p);
	}
	int query(int p,int x,int y)
	{
		int pl=t[p].l, pr=t[p].r;
		if(y<pl || pr<x)
		{
			return 0;
		}
		if(x<=pl && pr<=y)
		{
			return t[p].mx;
		}
		pushdown(p);
		return max(query(p<<1,x,y),query(p<<1|1,x,y));
	}
}T;
signed main()
{
	cin>>n>>q;
	T.build(1,1,n);
	while(q--)
	{
		int op,l,r,k;
		cin>>op>>l>>r;
		if(op==1)
		{
			cin>>k;
			T.place(1,l,r,k);
		}
		else if(op==2)
		{
			T.eat(1,l,r);
		}
		else
		{
			cout<<T.query(1,l,r)<<"\n";
		}
	}
	return 0;
}
```

---

### 题解 15：题解：AT_abc441_g [ABC441G] Takoyaki and Flip

- 作者：anke2017（UID 1076971）
- 发布时间：2026-01-19 12:01
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/m8cd6px6

赛时差点用这个题达成首次 ABC AK 了，呜呜呜。

看起来我们要维护的比区间加区间求最大的问题更强，考虑线段树。

对于一个（完整的）区间，

- 我们想要维护最大：一个数记下来就好了。
- 我们想要支持状态的区间翻转：直接打 `tag` 就好了。
- 我们想要支持区间加，那就要先知道现在有没有状态是向上的盘子，如果有，那么最大值就要 $+k$（因为向下的盘子始终为 $0$），否则，这次加就一点用都没有，啥都不干就好了。这也是维护一个 `tag` 的事。
- 然后你就发现，区间内的盘子居然可能初始不为空！于是我们再加一个 `tag`，表示有没有进行过翻转操作，以此在 `push_down` 的时候判断要不要清空区间。这里我的“清空”是直接两次翻转。

于是我们成功切了一道~~跟难的 F 一样水的~~ G 题。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
constexpr int maxn=2e5+10;
struct tree{
	int have[maxn<<2][2];//有没有朝上（朝下）的盘子
	int maxp[maxn<<2];//最大值
	int tag[maxn<<2];//tag，目前给向上的盘子加了多少
	bool flip[maxn<<2];//tag，现在有没有被翻转
	bool clear[maxn<<2];//tag，有没有进行过翻转
	void add_flip(int now){
		maxp[now]=0;//清空最大值，因为原来在上方的盘子现在朝下了，被清空了
    tag[now]=0;//前面加的也没了
		flip[now]^=1;//被翻转了
		clear[now]=1;//被翻转了
		swap(have[now][0],have[now][1]);//翻了之后，状态翻转了，赛时错这种地方了，没绷住
	}
	void add_k(int now,int k){
//如果现在有向上的盘子，就给它们 +k
		if(have[now][0])maxp[now]+=k,tag[now]+=k;
	}
	__inline int ls(int now){return now<<1;}
	__inline int rs(int now){return (now<<1)|1;}
	#define mid ((l+r)>>1)
	void push_down(int now){
		if(clear[now]){
//先清空区间内的盘子
			add_flip(ls(now));
			add_flip(rs(now));
			add_flip(ls(now));
			add_flip(rs(now));
		}
//有翻转的话，翻转
		if(flip[now])
			add_flip(ls(now)),
			add_flip(rs(now));
//最后打上加的 tag，因为区间加是在最后进行的
		add_k(ls(now),tag[now]);
		add_k(rs(now),tag[now]);
		tag[now]=0;
		flip[now]=clear[now]=0;
	}
	void push_up(int now){
		have[now][0]=have[ls(now)][0]|have[rs(now)][0];
		have[now][1]=have[ls(now)][1]|have[rs(now)][1];
		maxp[now]=max(maxp[ls(now)],maxp[rs(now)]);
	}
	void build(int now,int l,int r){
		have[now][0]=1;//初始时全是向上的盘子
		if(l!=r)build(ls(now),l,mid),build(rs(now),mid+1,r);
	}
//后面的都跟普通线段树一样，就不解释了
	void add(int now,int l,int r,int ql,int qr,int k){
		if(ql<=l&&r<=qr)add_k(now,k);
		else{
			push_down(now);
			if(ql<=mid)add(ls(now),l,mid,ql,qr,k);
			if(mid<qr)add(rs(now),mid+1,r,ql,qr,k);
			push_up(now);
		}
	}
	void flp(int now,int l,int r,int ql,int qr){
		if(ql<=l&&r<=qr)add_flip(now);
		else{
			push_down(now);
			if(ql<=mid)flp(ls(now),l,mid,ql,qr);
			if(mid<qr)flp(rs(now),mid+1,r,ql,qr);
			push_up(now);
		}
	}
	int query(int now,int l,int r,int ql,int qr){
		if(ql<=l&&r<=qr)return maxp[now];
		push_down(now);
		int ans=0;
		if(ql<=mid)ans=max(ans,query(ls(now),l,mid,ql,qr));
		if(mid<qr)ans=max(ans,query(rs(now),mid+1,r,ql,qr));
		return ans; 
	}
}sgt;
signed main(){
	ios::sync_with_stdio(false);cin.tie(0);
	int n,m;cin>>n>>m;
	sgt.build(1,1,n);
	for(int i=1;i<=m;i++){
		int t,l,r,x;cin>>t>>l>>r;
		switch(t){
			case 1:cin>>x;sgt.add(1,1,n,l,r,x);break;
			case 2:sgt.flp(1,1,n,l,r);break;
			case 3:cout<<sgt.query(1,1,n,l,r)<<'\n';break;
		}
	}
	return 0;
}
```

---

### 题解 16：题解：AT_abc441_g [ABC441G] Takoyaki and Flip

- 作者：wurang（UID 836786）
- 发布时间：2026-01-19 07:58
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/x6aauyec

官方题解给了 fhq-treap 做法，这里讲讲线段树做法。

对于第二个操作，如果一个盘子操作前是正面，那么他会被吃完，如果操作前是反面，那么它上面不会存在章鱼烧。那么我们需要维护这三个操作：
- 区间对于正面的盘子加 $x$。
- 区间清零，区间反转。
- 区间最大值。

这里主要讲第一个操作。

- 对于区间最大值为 $0$，维护正面的盘子数量以判断是否有盘子为正面即可。当有盘子为正面时，最大值即为 $x$。
- 对于最大值非 $0$，那么一定为正面，所以对于最大值直接加 $x$ 即可。

整理可得，如果有盘子为正面，区间最大值加 $x$ 即可。

那么需要维护的值也很清晰了：正面盘子数量，最大值，清零的懒标记，反转的懒标记，区间加的懒标记。


:::success[[submission](https://atcoder.jp/contests/abc441/submissions/72558198) & code]
```cpp
#include <bits/stdc++.h>
#define int long long
#define mid ((l + r) >> 1)
#define ls (p << 1)
#define rs (ls | 1)
#define _ 200005
using namespace std;

int rd(){int x = 0, f = 1;char c = getchar();for(; !isdigit(c); c = getchar()) if(c == '-') f = -1;for(; isdigit(c); c = getchar()) x = x * 10 + (c ^ 48);return x * f;}

struct node 
{
    int l, r, cnt, mx, lz_add;
    bool lz_zero, lz_flip;

    node operator + (const node x) const
    {
        node y;
        y.l = l, y.r = x.r;
        y.cnt = cnt + x.cnt;
        y.mx = max(mx, x.mx);
        y.lz_add = 0; 
        y.lz_zero = y.lz_flip = 0;
        return y;
    }
} t[4 * _];

#define ZERO(p) t[p].mx = 0; t[p].lz_add = 0; t[p].lz_zero = 1;
#define FLIP(p) t[p].cnt = (t[p].r - t[p].l + 1) - t[p].cnt; t[p].lz_flip ^= 1;
#define ADD(p, x) if (t[p].cnt > 0) t[p].mx += x;t[p].lz_add += x;

void push_down(int p) 
{
    if (t[p].lz_zero) 
    {
        ZERO(ls); ZERO(rs);
        t[p].lz_zero = 0;
    }
    if (t[p].lz_flip) 
    {
        FLIP(ls); FLIP(rs);
        t[p].lz_flip = 0;
    }
    if (t[p].lz_add) 
    {
        ADD(ls, t[p].lz_add); ADD(rs, t[p].lz_add);
        t[p].lz_add = 0;
    }
}

void build(int p, int l, int r) 
{
    t[p].l = l, t[p].r = r;
    if (l == r) 
    {
        t[p].cnt = 1; t[p].mx = 0;
        return;
    }
    build(ls, l, mid); build(rs, mid + 1, r);
    t[p] = t[ls] + t[rs];
}

void update_add(int p, int l, int r, int x) 
{
    if (l <= t[p].l && t[p].r <= r) 
    {
        ADD(p, x);
        return;
    }
    push_down(p);
    if (l <= t[ls].r) update_add(ls, l, r, x);
    if (r >= t[rs].l) update_add(rs, l, r, x);
    t[p] = t[ls] + t[rs];
}

void update_zero(int p, int l, int r) 
{
    if (l <= t[p].l && t[p].r <= r) 
    {
        ZERO(p);
        return;
    }
    push_down(p);
    if (l <= t[ls].r) update_zero(ls, l, r);
    if (r >= t[rs].l) update_zero(rs, l, r);
    t[p] = t[ls] + t[rs];
}

void update_flip(int p, int l, int r) 
{
    if (l <= t[p].l && t[p].r <= r) 
    {
        FLIP(p);
        return;
    }
    push_down(p);
    if (l <= t[ls].r) update_flip(ls, l, r);
    if (r >= t[rs].l) update_flip(rs, l, r);
    t[p] = t[ls] + t[rs];
}

int query(int p, int l, int r) 
{
    if (l <= t[p].l && t[p].r <= r) return t[p].mx;
    push_down(p);
    int res = 0;
    if (l <= t[ls].r) res = max(res, query(ls, l, r));
    if (r >= t[rs].l) res = max(res, query(rs, l, r));
    return res;
}

int n, q;
int opt, l, r;

signed main() 
{
    n = rd(), q = rd();
    build(1, 1, n);
    while (q--) 
    {
        opt = rd(), l = rd(), r = rd();
        if (opt == 1) update_add(1, l, r, rd());
        else if (opt == 2) 
        {
            update_zero(1, l, r);
            update_flip(1, l, r);
        } 
        else cout << query(1, l, r) << "\n";
    }
    return 0;
}
```
:::

---

