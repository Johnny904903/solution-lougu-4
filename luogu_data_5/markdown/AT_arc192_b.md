# AT_arc192_b [ARC192B] Fennec VS. Snuke 2

- 难度：提高+/省选−（difficulty=5）
- 标签：博弈论
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc192_b

## 题目描述

[problemUrl]: https://atcoder.jp/contests/arc192/tasks/arc192_b

Fennec 和 Snuke 正在玩一个棋盘游戏。

给定一个正整数 $N$ 和一个长度为 $N$ 的正整数序列 $A = (A_1, A_2, \dots, A_N)$。此外，存在一个初始为空的集合 $S$。

Fennec 和 Snuke 轮流进行以下操作（Fennec 先手）：

- 选择一个满足 $1 \leq A_i$ 的索引 $i$。将 $A_i$ 减去 $1$，若此时 $i \notin S$，则将 $i$ 加入集合 $S$。
- 当 $S = \{1, 2, \dots, N\}$ 时，最后执行操作的玩家被认定为胜者，游戏结束。

可以证明，在胜者确定前，玩家始终有可选的操作（即满足 $1 \leq A_i$ 的 $i$ 必然存在）。

假设双方均采取最优策略以争取胜利，请判定最终胜者。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $A_1$ $A_2$ $\dots$ $A_N$

## 输出格式

若胜者为 Fennec，输出 `Fennec`；若为 Snuke，输出 `Snuke`。

判题系统对大小写不敏感。例如，当答案为 `Fennec` 时，输出 `fennec`、`FENNEC` 或 `fEnNeC` 等均可被接受。

## 样例

### 样例输入 #1

```text
3
1 9 2
```

### 样例输出 #1

```text
Fennec
```

### 样例输入 #2

```text
2
25 29
```

### 样例输出 #2

```text
Snuke
```

### 样例输入 #3

```text
6
1 9 2 25 2 9
```

### 样例输出 #3

```text
Snuke
```

## 提示

### 约束条件

- $1 \leq N \leq 2 \times 10^5$
- $1 \leq A_i \leq 10^9$（$1 \leq i \leq N$）
- 输入均为整数

### 样例解释 1

例如，游戏可能按以下流程进行（不一定是双方最优策略的示例，但可证明在双方最优策略下 Fennec 仍会获胜）：
- 初始时，$A = (1, 9, 2)$，$S = \emptyset$。
- Fennec 选择 $i = 2$，$A$ 变为 $(1, 8, 2)$，$S = \{2\}$。
- Snuke 选择 $i = 2$，$A$ 变为 $(1, 7, 2)$，$S$ 保持 $\{2\}$。
- Fennec 选择 $i = 1$，$A$ 变为 $(0, 7, 2)$，$S = \{1, 2\}$。
- Snuke 选择 $i = 2$，$A$ 变为 $(0, 6, 2)$，$S$ 保持 $\{1, 2\}$。
- Fennec 选择 $i = 3$，$A$ 变为 $(0, 6, 1)$，$S = \{1, 2, 3\}$。此时游戏结束，Fennec 获胜。

翻译由 DeepSeek R1 完成

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：ARC192B题解

- 作者：Forgive_Me（UID 537997）
- 发布时间：2025-02-10 20:40
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/mk2w4o91

## ARC192B

前段时间刚学了博弈论，打 ARC 就撞上了，不到 10 分钟切了，也算是博弈论初学的检验了。

这里我以“我”的视角来看这个游戏，以“我”的必胜状态确定先后手的必胜状态。

为了形象一点，我将“如果 $i \notin S$，则将 $i$ 加入集合 $S$”称为“标记序列 $i$”，将“将 $A_i$ 减去 $1$”称为“从序列 $i$ 的 $A_i$ 个数中取走一个”，将 $A_i$ 为奇数的序列称为“奇数序列”，$A_i$ 为偶数的序列称为“偶数序列”。

先找到最后一步“赢”的状态——我称它为“标记最后一个新序列”。

考虑它的前置状态，  
如果对手“标记了倒数第二个新序列”，此时只剩下一个序列，我们将其“标记”就必胜。

这样，对手肯定不希望“标记倒数第二个新序列”，也就是说，对手能够做出这个操作，当且仅当其他 $n-2$ 个序列全部取空且轮到对手操作。

也就是说，我们的必胜点从“标记最后一个新序列”到了“取走前 $n-2$ 个序列的最后一个数”。

什么意思呢？就是先后手始终会在前 $n-2$ 堆中选择，直到选完为止。  
那么，胜负就决定在这 $n-2$ 个序列的 $A_i$ 总和的奇偶性。  
但是，我们并不知道这 $n-2$ 个序列分别是谁。

没关系，先来看先后手想要胜利的策略：

1.  先手：维护当前标记的序列 $A_i$ 之和为奇数。

2.  后手：维护当前标记的序列 $A_i$ 之和为偶数。

而我们知道，偶数是不影响和的奇偶性的，因此，**我们只需要关注那些奇数序列**。

我们站在**先手**的角度考虑。

如果当前被标记的序列的总和为**奇数**，我们就倾向于改变这个状态。  
那我们能够做出的，能够保持我们必胜状态的操作就有以下两种：
1.  标记一个新的 $A_i$ 为偶数的序列。
2.  继续取前面标记过的序列里的数。

如果当前被标记的序列的总和为**偶数**，我们就倾向于改变这个状态。  
那我们能够做出的，能够达到我们必胜状态的操作就只有一种：  
- 标记一个新的 $A_i$ 为奇数的序列。

但我们发现，上面“继续取前面标记过的序列里的数”实际上也是无效操作。  
为什么？因为它对我们最后影响胜负的总和奇偶性没有影响，也就是转移到了无效状态。

所以对于先手，我们只用考虑标记新的 $A_i$ 为奇数的序列的操作，后手同理。（注意只是必胜状态转移的考虑）。

我们假想一下，如果奇数序列的个数是无限的，我们的有效状态转移就会是这样（下面简称为奇）：

先手取奇—后手取奇—先手取奇—后手取奇……

**而先手或后手每取到奇数序列时，总和奇偶性改变，达到了他的必胜状态。**

那我们的结论就出来了：

> 当奇数序列有**奇数**个时，先手必胜，否则后手必胜。

考虑有没有边界情况没有考虑到的。

$n=1,2$ 此时特判很容易，不赘述了。

$n=3$ 此时我们只需要至少有一个奇数序列存在就先手必胜。

$n$ 再大的情况就没有特殊的了，用结论就好。

代码很简单，就不放了。

---

### 题解 2：题解：AT_arc192_b [ARC192B] Fennec VS. Snuke 2

- 作者：Dea_He（UID 380337）
- 发布时间：2025-02-15 21:31
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/kzof4vj6

~~怒看博弈论，遂会~~

考虑最后几个状态：

$n=1$ 时，先手必胜。

$n=2$ 时，后手必胜。即先手选择一个数，后手选另一个数，后手必胜。

$n=3$ 时，若数列中存在一个奇数，则先手必胜，否则后手必胜。显然。



---



$n>3$  时，分别讨论 $n$ 为偶数和 $n$ 为奇数，讨论时，先提两个位置。易证：当剩下 $2$ 个数时，若已入集合的 $sum$ 为奇数，先手必胜；否则后手必胜。（可由 $n=3$ 推导）

使问题转化为：从 $n$ 个数中，选 $(n-2)$ 个数，第 $(n-1)$ 轮的人尽可能使这 $(n-2)$ 个数和为奇数，第 $n$ 轮的人尽可能使这 $(n-2)$ 个数和为偶数。（注：此时所有被选择的数只加入了集合，奇偶性为减去后的）

若 $n$ 为偶数，第 $(n-1)$ 轮的人为 Fennec，第 $n$ 轮的人为 Snuke。

此时，尽可能使这 $(n-2)$ 个数和为奇数，S尽可能使这 $(n-2)$ 个数和为偶数。S为第 $(n-2)$ 轮的人，显然，S 的策略是：F 选奇数，S 也选奇数；F 选偶数，S 也选偶数。当 S 策略可被满足时，即奇数个数（或偶数个数）为偶数时，S必胜。

![](https://cdn.luogu.com.cn/upload/image_hosting/6jg3bv24.png)

若 $n$ 为奇数，第 $(n-1)$ 轮的人为 Snuke，第 $n$ 轮的人为 Fennec。

此时,F 尽可能使这 $(n-2)$ 个数和为偶数，S 尽可能使这 $(n-2)$ 个数和为奇数。可以分讨奇数个数奇偶性和偶数个数奇偶性。

图注：状态为(奇数个数奇偶性,偶数个数奇偶性)，$0$ 代表偶数，$1$ 代表奇数。因为 $n$ 为奇数，所以讨论 $(1,1)$ 和 $(0,0)$，且最后一步必为 F。这里只讨论 $(0,0)$，$(1,1)$ 同理。

![](https://cdn.luogu.com.cn/upload/image_hosting/y7e0i0p2.png)

由于最后一轮由 F 决定，所以 F 会尽可能让状态变成 $(0,1)$。可得 F 获胜的状态为：有偶数个奇数。

附代码：

```cpp
#include<bits/stdc++.h>

using namespace std;

namespace hwq {
	const int MAXN=2e5+5;
	
	int n;
	int s[MAXN];
	
	int main() {
		
		scanf("%d",&n);
		for (int i=1; i<=n; i++) scanf("%d",&s[i]); 
		
		int cnt0=0,cnt1=0;
		for (int i=1; i<=n; i++) {
			if (s[i]%2==0) cnt1++;
			else cnt0++;
		}
		
		if (n==1) {
			printf("Fennec");
			return 0;
		}
		if (n==2) {
			printf("Snuke");
			return 0;
		}
		if (n==3) {
			if (cnt0) printf("Fennec");
			else printf("Snuke");
			return 0;
		}
		 
		if ((n-2)%2==0) {
			if (cnt1%2==0) printf("Snuke");
			else printf("Fennec");
		} else {
			if (cnt1%2==0) printf("Fennec");
			else printf("Snuke");
		}
		return 0;
	}
}

int main() {
//	while (1) //1M
	hwq::main();
	return 0;
} 
```

---

### 题解 3：ARC192B 题解

- 作者：sodalyghat（UID 287076）
- 发布时间：2025-02-16 13:44
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/ho15vwpj

### 思路
首先只有一堆的时候一定先手赢，两堆的时候后手赢，这两种情况没有分析价值，所以我们来看三堆的情况。可以发现当且仅当三堆都是偶数的时候先手才会输，否则先手都可以第一次选择一堆奇数的，如果后手选择拿另一堆，先手拿最后一堆就胜利了，如果选择拿先手拿过的一堆，先手就和他把第一堆拿完，这是后手还是不得不选一堆新的，先手同样能赢。

这启示我们大小为奇数的堆对胜利更有作用。那我们不妨把每个奇数堆大小看作一，偶数堆看作零，因为多余的大小都可以通过双方来回拿来消耗掉。这样就很明了了，如果奇数堆有奇数个，那么先手拿到最后一堆，否则后手拿到最后一堆。

### 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
namespace Luo_ty{
	const int MAXN = 200005;
	int a[MAXN]; 
	int main(){
		int n;
		scanf("%d", &n);
		int cnt = 0;
		for(int i = 1;i <= n;i++){
			scanf("%d", &a[i]);
			cnt += a[i] & 1;
		}
		if(n == 1) printf("Fennec");
		else if(n == 2) printf("Snuke");
		else if(n == 3){
			if(cnt) printf("Fennec");
			else printf("Snuke");
		}
		else{
			if(cnt & 1) printf("Fennec");
			else printf("Snuke");
		}
		return 0;
	}
}
int main(){
	return Luo_ty::main();
}//International Milan is the best team.
```

---

### 题解 4：题解：AT_arc192_b [ARC192B] Fennec VS. Snuke 2

- 作者：keep_silence（UID 527064）
- 发布时间：2025-02-14 21:35
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/fde76hrc

这道题看着很难，但是我们仔细手玩一下样例，就会发现，只有一个数时，先手必胜，两个数，后手必胜，三个数时，谁先对第二个数进行操作谁必败，那么两个人就会争相减第一个数，那如果这个数是奇数，那么最后一次肯定是先手减的，也就是说只要先手去操作奇数就赢了，所以三个数时只要有奇数，先手就胜了。

有四个数时，问题可以转换一下，只要有两个数被减成零，那么把第二个数减成零的就必胜，所以先手只要选择两个数，两个数的和为奇数，那么先手就赢了，所以只要有奇数有偶数，那么先手必胜。

有五个数的时候，就可以转换成谁先把前三堆石子取完，谁就赢了，也就是有奇数个奇数的时候，就是先手必赢，剩下的我们大胆猜测，奇数个奇数先手赢，否则后手。然后赛时过了，代码就不给了。

---

### 题解 5：题解：AT_arc192_b [ARC192B] Fennec VS. Snuke 2

- 作者：Qiuliyang（UID 1303297）
- 发布时间：2026-09-28 13:15
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/o5wbpqxl

# 题解：AT_arc192_b [ARC192B] Fennec VS. Snuke 2

似乎不难，分讨和 corner case 有点多。

## 思路

### 对于 $n \le 3$ 的情况

大手一挥直接判掉。

### 对于 $n > 3$ 的情况

我们尝试进行一些简单转化。

第一个取到最后一堆的获胜等价于第一个取到倒数第二堆的失败。

而取到倒数第二堆的失败等价于大家都不想取到倒数第二堆，从而都在已经取了的 $n-2$ 堆中尽可能地取。

于是又可以演变为奇偶性问题，若是这 $n-2$ 堆的和为奇数则 Fennec 获胜，否则 Snuke 获胜。

然而统计 $n-2$ 堆的奇偶性是困难的，我们不妨用总和减去没取到的那两堆。

于是对 $\sum_{i=1}^n a_i$ 的奇偶性分讨。我们设有 $cnt_0$ 个 $a_i$ 为偶数，$cnt_1$ 个 $a_i$ 为奇数。

不难发现，总有一方的策略可以归结为取完所有的奇数堆或偶数堆，这样剩下的两堆之和必定是偶数，则这一方会获胜。

当 $cnt_0$ 和 $cnt_1$ 相差大于 $1$ 的时候肯定是可以满足的（哪怕是后手）。一直取较小的那边即可。

接下来我们分讨 $cnt_0$ 和 $cnt_1$ 之差小于等于 $1$ 的时候。

若差值为 $1$，此时是先手要取遍其中一种奇偶性（即 $n$ 为奇数，并且 $cnt_1$ 为奇数）。则先手策略是一直取较小的那边即可。

若差值为 $1$，此时是后手要取遍其中一种奇偶性（即 $n$ 为奇数，并且 $cnt_1$ 为偶数）。此时后手需要一定的技巧性，若先手第一步取了较少的那边，那么后手一直取较少的那边即可。否则，后手应当尽可能地市两边数量一样多，必定可以构造出一种方案使得最后剩下两堆奇数和两堆偶数，而且此时先手走。（当然也可以把这种情况也可以看做先手取完一次后演变为下文中的 $n$ 为偶数且 $cnt_1 = cnt_0$ 的情况）

若差值为 $0$，此时是先手要取遍其中一种奇偶性（即 $n$ 为偶数，并且 $cnt_1$ 为偶数）。则先手可以先选一堆奇数的，然后若后手取了另一堆奇数的，则此后一直取奇数的即可。否则后手取偶数则跟它取同一堆，直到后手取完某次之后演变为差值为 $1$，**此时的先手**要取遍其中一种奇偶性的情况。

若差值为 $0$，此时是后手要取遍其中一种奇偶性（即 $n$ 为偶数，并且 $cnt_1$ 为偶数）。则不管先手第一步取了哪一堆都可以演变为差值为 $1$，**此时的先手**要取遍其中一种奇偶性的情况。

### AC code

虽然分讨麻烦了一点，但是代码实现起来极度简单。

```cpp
#include<bits/stdc++.h>
using namespace std;
int n,a[200005],cnt[2];
int main()
{
	cin >> n;
	for(int i = 1; i <= n; i++)
	{
		cin >> a[i];
		cnt[a[i]%2]++;
	}
	if(n == 1)
	{
		cout << "Fennec\n";
		return 0;
	}
	if(n == 2)
	{
		cout << "Snuke\n";
		return 0;
	}
	if(n == 3)
	{
		if(cnt[1] == 0) cout << "Snuke\n";
		else if(cnt[1] >= 1) cout << "Fennec\n";
		return 0;
	}
	if(cnt[1] % 2)
	{
		cout << "Fennec\n";
	}
	else
	{
		cout << "Snuke\n";
	}
	return 0;
}
```

---

### 题解 6：题解：AT_arc192_b [ARC192B] Fennec VS. Snuke 2

- 作者：snowingfish（UID 822494）
- 发布时间：2026-09-24 15:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5loh290r

从 NOIP 模拟赛来的。

很轻松地发现，当 $n=1$ 时，必然是 `Fennec` 赢，因为他先手，选走了唯一一个 $S$ 的元素；当 $n=2$ 时，必然是 `Snuke` 赢，因为 `Fennec` 先手只能选择一个元素，此时 `Snuke` 操作的时候，最优就是选择剩下的那个元素并获胜。（本来是本着骗分的态度写了这两个特判，后面解释为什么需要特判）

那么对于 $n\ge 3$ 如何处理呢？

`Ferres` 为了不让 `Snuke` 赢，必然是强迫他最后一次选择的时候，$S$ 中还有两个元素。然而，`Snuke` 也是这么想的。我们可以称“留两个元素”为“失败状态”，两者都希望让对方到达这个状态，且自己不到这个状态。（然后就知道为什么 $n=1,2$ 需要特判了吧！）

一种最优策略的构造方式是：

- 如果 $S$ 中还有 $\ge 3$ 元素的余量，那么选一个没人选过的 $i$。
- 否则，选择一个已经有人选的 $i$，直到没有办法继续选择。

为什么这样做是合理的？实际上你也可以先选重复的 $i$，再选择新 $i$，不过就是交换一下操作顺序罢了，不影响最终结果。

对于每个人，我们可以通过调整法，选择具体选择哪些 $i$。

设最后两个未被选择的元素为 $x,y$。

此时如果继续操作已经加入 $S$ 的元素，则这些操作不会结束游戏；真正结束游戏的操作一定是选择 $x$ 或 $y$。

因此设当前剩余的“安全操作次数”为 $T=\sum_{i\in S}(A_i-1)$

如果 $T$ 为奇数，那么当前玩家可以把所有安全操作消耗完，并让对手被迫选择最后一个元素输掉。

如果 $T$ 为偶数，那么当前玩家消耗完安全操作后轮到自己，只能选择最后一个元素，因此失败。

所以：当前玩家胜利 $\Leftrightarrow T$ 为奇数。

如果 $A_i\equiv 1\pmod{2}$ 的 $i$ 有奇数个，那么先手 `Fennec` 会输，因为一旦 `Snuke` 选中了奇数 $A_i$，那么他的 $T\equiv 0\pmod{2}$，同时他无法进行任何让 `Snuke` 的 $T$ 继续为偶数的操作。反之亦然。

然后你会发现第一个样例过不了，$n=3$ 需要进行特判：如果有两个奇数 $A_i$，那么先手选择任意一个奇数就可以赢，因为可以转换成让对方只有两个可以选择的元素的状态。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int n,a[200010];
string f="Fennec",s="Snuke"; 
signed main(){
	ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>a[i];
	}
	if(n==1){
		cout<<f;
		return 0;
	} 
	if(n==2){
		cout<<s;
		return 0;
	}
	int cnt=0;
	int sum=0;
	for(int i=1;i<=n;i++){
		if(a[i]%2==1)cnt++;
	}
	if(n==3&&cnt){
		cout<<f;
		return 0; 
	} 
	if(cnt%2){
		cout<<f;
	}
	else cout<<s;
	return 0;
}
```

---

### 题解 7：题解：AT_arc192_b [ARC192B] Fennec VS. Snuke 2

- 作者：lbdontknow（UID 664908）
- 发布时间：2026-05-21 17:25
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/thpuv96c

来个不用完全想到正解的做法。  

首先可以发现，剩两堆的时候先手必输。  

然后考虑对于每一堆具体的数而言，只有奇偶性是需要考虑的。  

假设轮到某个人，前面已经取了若干堆，不难发现此时的胜负条件只跟剩下的奇数堆 $a$，偶数堆的数量 $b$ 以及前面已经被取过堆剩下的总数的奇偶性 $c$ 有关。

所以我们可以写出一段暴搜代码。

```cpp
bool dfs(int a, int b, int c){
    if(a + b == 2)
        return c;//剩两堆，剩奇数个可取则先手，否则后手赢
    if(a + b == 1)
        return true;//特判 n = 1 的情况
    if(a && dfs(a - 1, b, c ^ 1) == false) 
        return true;
    if(b && dfs(a, b - 1, c) == false)
        return true;
    if(c && dfs(a, b, c ^ 1) == false)
        return true;
    return false;
}   
```

然后发现这样的时间复杂度不会超过 $O(3^n)$。  
然后我们发现这个东西只与 $a$ 和 $b$ 的奇偶性相关，只是剩下两三堆的时候胜负没那么好判定。  
所以我们就可以把 $a$ 和 $b$ 根据奇偶性缩小到一个比较小的数再暴搜。  
算是相对正确的乱搞吧，赛时找不出正解可以这么干。
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long 


void DEBUG_print(){
    cerr << '\n';
}
template<typename T, typename... Args>
void DEBUG_print(const T a, Args... args){
    cerr << a << ' ';
    DEBUG_print(args...);
}
#define DBG(...) DEBUG_print(#__VA_ARGS__, ":", ##__VA_ARGS__)
#define rep(i, a, b) for(int i = (a) ; i <= (b) ; i++)
#define per(i, a, b) for(int i = (b) ; i >= (a) ; i--)
#define MP make_pair
#define all(a) begin(a), end(a)
#define fi first
#define se second
typedef pair<int, int> P;

constexpr int INF = 0x3f3f3f3f3f3f3f3f;
constexpr int N = 2000000 + 10;
constexpr int mod = 998244353;
constexpr int dx[4] = {1, 0, -1, 0}, dy[4] = {0, 1, 0, -1};

template<typename T>
bool chkmin(T &a, const T &b){
    return b < a ? a = b, 1 : 0;
}
template<typename T>
bool chkmax(T &a, const T &b){
    return b > a ? a = b, 1 : 0;
}
template<typename T, typename F>
T bin_minans(T l, T r, F f){
    T res;
    while(l <= r){
        T mid = (l + r) / 2;
        if(f(mid)){
            res = mid, r = mid - 1;
        }
        else l = mid + 1;
    }
    return res;
}
template<typename T, typename F>
T bin_maxans(T l, T r, F f){
    T res;
    while(l <= r){
        T mid = (l + r) / 2;
        if(f(mid)){
            res = mid, l = mid + 1;
        }
        else r = mid - 1;
    }
    return res;
}
template<typename T>
void read(T &x){
    x = 0;
    int f = 1;
    char ch = getchar();
    while(ch < '0' || ch > '9') f = (ch == '-' ? -1 : 1), ch = getchar();
    while(ch >= '0' && ch <= '9') x = (x << 1) + (x << 3) + (ch ^ 48), ch = getchar();
    x *= f;
}
template<typename T, typename... Args>
void read(T &x, Args&... args){
    read(x), read(args...);
}

bool dfs(int a, int b, int c){
    if(a + b == 2)
        return c;
    if(a + b == 1)
        return true;
    if(a && dfs(a - 1, b, c ^ 1) == false)
        return true;
    if(b && dfs(a, b - 1, c) == false)
        return true;
    if(c && dfs(a, b, c ^ 1) == false)
        return true;
    return false;
}   
signed main(){
    int a = 0, b = 0;
    int n;
    read(n);
    rep(i, 1, n){
        int x;
        read(x);
        if(x & 1)
            b++;
        else 
            a++;
    }
    if(b & 1)
        chkmin(b, 7ll);
    else 
        chkmin(b, 6ll);
    if(a & 1)
        chkmin(a, 7ll);
    else 
        chkmin(a, 6ll);
    if(dfs(a, b, 0))
        puts("Fennec");
    else 
        puts("Snuke");
    return 0;
}
```

---

### 题解 8：题解：AT_arc192_b [ARC192B] Fennec VS. Snuke 2

- 作者：Hoshino_Echo（UID 547238）
- 发布时间：2025-09-11 19:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ivmymf88

感觉这题对于我来说很有纪念意义。

本人在信息课思考了一个做法假了但是没有完全假，于是获得了 60 AC 4 WA 的好成绩。

后来反应过来就没破防了。

我们考虑，如果只剩 $1$ 堆没取，我们一定会去取这一堆。

然后还剩 $2$ 对的话，**这时的**后手必胜。

显然，最后其他 $n-2$ 堆一定会被取完。

然后，我们发现：先手想要到所有已被选的和为奇数，而后手想要为偶数。

然后我们就发现，我们只要记录可以改变奇偶的奇数的堆数就可以了。

---

